# 有限组复弧共用一份驻定表

**条件定理，研究推导待复核。** 将[单轴互易](axis.md)用于[峰上的长度估计](../relative/README.md#真实访问的两个端点)。只需一元复弧上的 Ward 递推。关键是同一有限组弧的标记二点要能从一份局部代数的数据投影得到。允许截面有附加方程、常数配对只检测实际方向。这里复用 Ising 的[复弧整依赖判据](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Arc/Criterion.lean)和[解析逼近](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Approx/Artin.lean)。

## 只取能被一元弧分开的商

设实解析芽 $F=(f,g):(\mathbb R^r,0)\to(\mathbb R^{r+s},0)$，$D=DF$，$\mathfrak m=(x_1,\ldots,x_r)$。在实截断代数
$$
             \mathcal A_m=\mathbb R\{x\}/(F,\mathfrak m^{m+1})
$$
上取所有如下实代数同态 $\psi$。选 $0\le j\le m$ 以及
$$
             z\in(t\mathbb C[t]/t^{j+1})^r,\qquad F(z)=0\bmod t^{j+1},
$$
代入 $x=z$，目标取[常数为实数的复弧](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Arc/RealForm.lean) $C_j=\mathbb R+t\mathbb C[t]/t^{j+1}$。令
$$
             \mathcal B_m=\mathcal A_m/\bigcap_\psi\ker\psi .
$$
只需至多 $\dim_{\mathbb R}\mathcal A_m$ 份弧即可取到这个交，每当尚有差距便选一份使当前交严格变小的弧。于是 $\mathcal B_m$ 是这些弧同时代入的像，具有实剩余域。其余弧也都经它分解。一般 $\mathcal B_m$ 更小。例如 $F=(x^2,y^2)$、$m\ge2$ 时 $xy\ne0$ 于 $\mathcal A_m$，可是在每个测试弧中 $x,y$ 的阶数都至少为 $\lceil (j+1)/2\rceil$，故 $xy=0$ 于 $\mathcal B_m$。

**判据。** 指定一份实 $r\times(r+s)$ 矩阵 $B_0$。假设对任意大的 $m$，在 $\mathcal B_m$ 上有矩阵 $B_m$ 使
$$
             B_m(0)=B_0,\qquad B_mD=(B_mD)^\mathsf T .             \tag{1}
$$
这里先微分再取商。则存在实解析 $B$ 满足
$$
       B(0)=B_0,\qquad
       |BD-(BD)^\mathsf T|\le C |F|                                  \tag{2}
$$
于实原点附近。若 $B_0$ 满足峰方向正性，(2) 就是[长度证明中](../relative/README.md#真实访问的两个端点)所需的小量，因为 $|F(x_i)|=O(d_i)$ 而 $x_i\to0$。该结论无需 $D$ 为方阵。

例如在 $\mathcal B_m$ 上有到标记空间的 $K,L$ 以及 $H,U$，取 $v^\mathsf T B_m c=H(Kv,Lc)$。只要在选中的有限组弧上分别成立
$$
          LD=(U-1)K,\qquad H=H^\mathsf T,\qquad
          H(UKv,Ku)=H(Kv,UKu),                                     \tag{3}
$$
便有 (1) 的第二式。最后一项由[单轴比较](axis.md#一条轴的两点)得到，允许在各弧上使用不同的响应、减项、坐标基，只需 (3) 确实算的是同一 $B_m$ 的各个投影。应用该文时 $C_j$ 嵌入 $\mathbb C[t]/t^{j+1}$，系数微分落在 $\mathbb C[t]/t^j$，故零阶标量核可先取实数值再作复双线性延拓。有限代数上的[驻定泛函](../relative/reverse.md)若已给定同一代数上的反向算子，投影后仍满足相应归一方程，故由唯一性和投影后的驻定泛函相同。未证明独立逐弧求得的标记配对自动拼成 (1)。

## 证明解析上盖

把每份 $B_m$ 提为多项式。所有有限复弧测试下，
$$
       \psi\big((\widehat B D)_{ij}-(\widehat B D)_{ji}\big)=0
$$
和 $\widehat B(0)=B_0$ 是未知形式矩阵系数的线性方程，每式只用有限项。任意有限子系由足够大的 $m$ 解出，故有共同形式解。直接把每式的有限支撑左端向量赋值为右端常数，有限相容性保证在张成空间上定义了线性泛函，延拓到全部有限支撑向量即得。参见[同一形式配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Arc/Formal.lean)。

令 $R=\mathbb C[[x]]$，$I=(F)\subset R$。任一局部 $\mathbb C$ 代数同态 $R\to\mathbb C[t]/t^{j+1}$ 杀掉 $\mathfrak m^{j+1}$，故杀掉 $I$ 时恰是上述测试之一的复线性延拓。对每个反对称项 $u=(\widehat B D)_{ij}-(\widehat B D)_{ji}$，上述[复弧判据](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Arc/Criterion.lean)给某个整数 $n\ge0$ 使
$$
                         u^{n+1}\in I(I+(u))^n .                     \tag{4}
$$
这里 $R$ 是剩余域为 $\mathbb C$ 的 Noether 局部整环，该判据对 $I$ 只要求有限生成。(4) 是整依赖，允许 $u\notin I$。这解释了为何单轴递推没有必要覆盖 $\mathcal A_m$ 中每个无法由弧检测的方向。

每个 (4) 取一份有限生成元组合，固定各自的次数，未知量为矩阵与这些组合的系数。对全部 $i,j$ 同时得到有限个收敛幂级数系数的多项式方程。由[保常数项的 Artin 逼近](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Approx/Artin.lean)有同一方程的复收敛解，矩阵常数仍为 $B_0$。有限缩邻域后其各反对称项满足
$$
                      |u|^{n+1}\le C|F|(|F|+|u|)^n .
$$
分 $|u|\le|F|$ 及其补即有 $|u|\lesssim |F|$。在实片取矩阵实部，因 $D$ 实，得 (2)。

最后，在固定 $D,F$ 后，所有使 (1) 可解的常数 $B_0$ 组成有限维实空间中的递减线性子空间。递减性来自同一批低阶测试，也可由 $\mathcal B_{m+1}\to\mathcal B_m$ 看到。因此存在某个有限门槛 $m_*$，只检验该阶便足够。证明没有给出门槛上界，不能以几个相邻阶维数相同判定。
