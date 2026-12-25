# 双层极点的空间磁化没有非主方向

**研究推导，待复核。** 沿用[双层极点](../planes/pressure.md#假设与尺度)的全部条件和记号。取 $N=3,4$，三维方窗满足[平方尾条件 (6)](../../../dimer-hit/highpass.md#临界自由态上的充分输入)，假设单层亏损 $d\to0$。取 $\eta=d^{1/4}$，双层律 $\mathbb P_W$ 的权为 $e^W$。用 $V=\eta M,\ V'=\eta M'$。下文消去[局部磁化分解 (2)](rank.md#结论)右边的**整个第二项**，并得到跨层矩阵在 Hilbert–Schmidt 范数下的秩一近似。没有用精确全分量压力。

## 对任意随窗变化的表

对任意确定性实表 $a$ 记 $\bar a=\sum_i v_i^2 a_i$。有
$$
 \boxed{\qquad
 \lim_R\ \sup_{|a_i|\le1}
 \mathbb E_W\left|\eta\sum_i v_i(a_i-\bar a)Y_i\right|^p=0
 \qquad (1\le p<\infty).
 \qquad}                                                        \tag{1}
$$
换成另一层结论相同。特别，取[局部磁化稿](rank.md#结论)的任意联合极限，
$$
             m(x)=V \quad (\pi\text{-几乎处处})\quad\text{几乎必然}.
$$
后一句只需对该文可数个分区格同时应用 (1)。证明的要点是在极点下方把剩余质量的相对大小压到 $O(s^{-2})$，再沿**全实轴**施加有号场。只用原点附近的幂级数不能完成最后一步。

### 读数的联合极限

取任意一列 $|a_i|\le1$，写 $b_i=(a_i-\bar a)/2$，$D_b=\eta\sum_i v_i b_iY_i$。取未归一测度
$$
 d\mu_R=(\eta/D)^N e^W\,d(\nu\otimes\nu).
$$
这里 $D$ 是非主模的行列式因子，与 $D_b$ 不同。在 $(T,V,D_b)$ 上沿任意子列可再取联合极限 $\mu$。令 $L=\operatorname{tr} T$。有
$$
 \begin{split}
 \mu &=\mu_*+\rho,\qquad \rho\ge0,\\
 \mu_* &= (2\pi)^{-N/2}\int F(|u|^2)
                         \,\delta_{(uu^{\mathsf T},u,0)}\,du,\\
       &\qquad |V|^2\le L,\qquad |D_b|^2\le L \quad (\mu\text{-几乎处处}).
 \end{split}                                                      \tag{2}
$$
确实，[半正定比较](rank.md#分区及极限密度)前的论证对任意空间单位向量成立。用 $v b$ 除以其二范数，注意 $\|v b\|_2\le1$，得紧性和所需界，零向量可略去。主项上 $D_b=0$ 也适用于变动的表。在秩一辅助场证明中给定 $u$，用[有号场 (2)](../response/ising.md#单层与实场)将单层的 $M$ 倾斜以 $u/\eta$，$\sum v_i b_iY_i$ 的线性预报项为零，中心化涨落一致紧。乘 $\eta$ 后趋零。按[矩阵极限 (2)](../planes/pressure.md#矩阵极限)使用同一截断、正测度比较即可保留 $D_b$。由该页 (3) 和 (1)，
$$
 \int L^j e^{-s L}\,d\rho\le C_j s^{-N/2-2-j}
                    \qquad(s\ge1,\ j=0,1,2,\ldots).
                                                                    \tag{3}
$$
具体地，$L=x+y$ 的两块迹密度上界为 $C x^{2/2-1}y^{(N-2)/2-1}xy$，缩放两个积分变量即给 (3)。

### 退到极点下方

对任意固定 $s\ge1$，将 $\mu_R,\mu$ 乘 $e^{-sL}$ 后分别归一，用 $\mathbb E_{R,s},\mathbb E_s$ 表示。格上这是把竖边强度改为 $1-s\eta^2$，对充分大的窗仍是零场铁磁图。换测度保持上述联合弱收敛。确实，
$$
 \int e^{-2sL}\,d\mu_R=(\eta/D)^N\mathbb E e^{(1-2s\eta^2)W}\le\mu_R(1)
$$
对充分大的窗由指数级数的非负系数成立。$V,D_b$ 的任意固定阶矩也收敛。为说明一致可积，原 $\mathbb P_W$ 下 $V$ 的任意固定阶矩由[磁化插入](../planes/pressure.md#只需余迹在极点尺度下消失)有界。有号表的单轴偶矩以逐项绝对值估计后至多为 $V$ 同轴偶矩，因为整张双层图的单轴矩逐项非负。再用 Cauchy 即可。

令 $Z_s=\int e^{-s L}\,d\mu$，$c_N=2^{-N/2}$。由 $F(0)=1$、$F'(0)=0$ 及 $0\le1-F(x)\le x^2/4$，主项在缩放 $u\mapsto u/\sqrt s$ 后可与高斯积分直接比较。结合 (2)、(3)，
$$
 \begin{aligned}
 Z_s&=c_N s^{-N/2}(1+O(s^{-2})),\\
 \mathbb E_s (V^1)^2&=(2s)^{-1}+O(s^{-3}),&
 \mathbb E_s(V^1)^4&=3(2s)^{-2}+O(s^{-4}),\\
 0\le J_s&:=3(\mathbb E_s(V^1)^2)^2-\mathbb E_s(V^1)^4
                      \le C s^{-4},&
 \mathbb E_s(D_b^1)^2&\le C s^{-3}.
 \end{aligned}                                                     \tag{4}
$$
$J_s$ 的符号也直接由格上单轴 Lee–Yang 传递。这里 $s$ 在取格点极限时固定，(4) 是极限测度中关于 $s$ 的估计。

### 用全实轴逐个排除非零偏差

对任意固定 $z\in\mathbb R$，在整张退耦后的双层图上使用[有号场 (3)](../response/ising.md#单层与实场)。取纵轴为第二轴，支配窗是第一层的 $V^2$（上标指分量），横场读数为 $szD_b^1$。该估计只需逐点支配和支配窗的四阶矩，不需它为新图的 Perron 向量。具体地，若支配读数方差为 $\sigma^2$，先将其除以 $\sigma$，场系数比上界为 $s|z|\sigma$，四次余项中的归一化亏损为 $J_{R,s}/(3\sigma^4)$，其中 $J_{R,s}$ 是 (4) 对应的格上量。第二层的零权可先用正权逼近。故
$$
 \log\mathbb E_{R,s} e^{szD_b^1}
 \le \tfrac12 s^2 z^2 \mathbb E_{R,s}(D_b^1)^2+
                              C s^4 z^4 J_{R,s}.
$$
取格点极限，对左侧用下半连续性，再用 (4)，
$$
 \boxed{\qquad
 \int \exp\{s(zD_b^1-L)\}\,d\mu
 \le Z_s \exp\{C(z^2/s+z^4)\}.
 \qquad}                                                           \tag{5}
$$
若 $zD_b^1>L$ 有正质量，令 $s\to\infty$ 即矛盾。对所有正负整数 $z$ 同时成立便给出 $D_b^1=0$。对每个分量同理。这一步始终使用同一个未倾斜的联合极限 $\mu$。由原权下矩一致可积，任意变动表列可再抽到 $p$ 阶矩趋零的子列，遂得 (1)。

## 跨层二点的全部非主特征值

在实际的双层律下写
$$
 B_{ij}=\eta^2\mathbb E_W Y_i^1{Y'_j}^1,\qquad
 b_0=v^{\mathsf T}Bv,\qquad P=I-vv^{\mathsf T}.
$$
则
$$
 \boxed{\quad \|B-b_0 vv^{\mathsf T}\|_{\rm F}\to0,\qquad
      \sup_{\|w\|_2\le1}\mathbb E_W
       \left|\eta\sum_i (Pw)_iY_i\right|^2\to0 .\quad}             \tag{6}
$$
这里不要求 $w_i/v_i$ 有界。确实，$B\succeq0$ 由两层同矩的平方和展开，$\operatorname{tr}B=O(1)$。由[空间权重 (2)](../planes/spatial.md#结论)，
$$
         B_{ii}\le C v_i^2+e_i,\qquad e_i\ge0,\quad\sum_i e_i=o(1).
$$
所以 $PBP$ 的对角也至多为 $C'v_i^2+2e_i$，只需在 $B$ 的半范数下用平方三角不等式。若它有单位特征向量 $w$ 的特征值至少为某固定 $\epsilon>0$，则 $\epsilon w_i^2\le C'v_i^2+2e_i$。逐项截到 $|w_i|\le\sqrt{C'/\epsilon}\,v_i$ 得 $\tilde w$，有 $\|w-\tilde w\|_2^2\le2\sum e_i/\epsilon=o(1)$。因 $\|B\|\le\operatorname{tr}B$，可将该向量的二次型换成 $\tilde w^{\mathsf T}PBP\tilde w$，误差趋零。后者按 (1) 与两层间 Cauchy 趋零，矛盾。

于是 $\|PBP\|_{\rm op}\to0$，而 $\|PBP\|_{\rm F}^2\le\operatorname{tr}(B)\|PBP\|_{\rm op}$，$\|PBv\|_2^2\le b_0\|PBP\|_{\rm op}$，得到第一式。同层矩阵与 $B$ 的差为半份层差的协方差乘 $\eta^2$，其算子范数至多 $\eta^2/2$，见[双层观测](rank.md#分区及极限密度)前的证明。这给出第二式。

**尚缺的量。** 由 (6)，若[极点余迹](../planes/pressure.md#只需余迹在极点尺度下消失)不消失，正的剩余迹必须分散到愈来愈多个特征方向，每个方向所占份额趋零。即使随窗最优选取任意固定个空间方向，也读不到这部分迹。需要的是 $PBP$ 的迹范数趋零。另一个等价目标是对每个 $\epsilon>0$ 找固定整数 $k$，使 $B$ 的第 $k$ 个以后的特征值之和的上极限小于 $\epsilon$。等价性由 (6) 和特征值极小极大原理直接得到。

## 同层矩阵的平方和与两对副本

事实上同层也有 Hilbert–Schmidt 结论。置 $A_{ij}=\eta^2\mathbb E_W Y_i^1Y_j^1$。有不依赖空间维数和窗点数的有限图估计
$$
 \boxed{\quad
   \|A-B\|_{\rm F}^2\le \eta^2\operatorname{tr}B .
 \quad}                                                            \tag{7}
$$
仍用高斯观测 $H=Y+Y'+G$。取空间单位向量 $w$，在同一实轴上记 $S=w\cdot Y^1$，$h=w\cdot H^1$。令 $a=w^{\mathsf T}Aw/\eta^2,\ b=w^{\mathsf T}Bw/\eta^2$。则
$$
 \mathbb E_W h^2=1+2(a+b),\qquad
 \mathbb E_W h S=a+b,\qquad
 \mathbb E_W(\mathbb E_W[S\mid H])^2=b .
$$
最后一步用给定 $H$ 后的条件独立同分布。由 Cauchy，$(a+b)^2\le b(1+2(a+b))$，即 $a^2-b^2\le b$。又 $a\ge b\ge0$，故 $(a-b)^2\le b$。对 $A-B$ 的一组单位特征基求和即得 (7)。

从实际的 $\mathbb P_W$ 独立取两对 $(Y,Y')$ 与 $(\widetilde Y,\widetilde Y')$。若 $Z$ 为第一对中任一层，$\widetilde Z$ 为第二对中任一层，则
$$
 \eta^2\sum_i Z_i\widetilde Z_i^{\mathsf T}
 -\left(\eta\sum_i v_i Z_i\right)
       \left(\eta\sum_i v_i\widetilde Z_i\right)^{\mathsf T}
       \longrightarrow0\qquad\text{于 }L^2.                         \tag{8}
$$
确实每个实矩阵元的二次矩恰为 $\|PAP\|_{\rm F}^2$，由 (6)、(7) 趋零。这个结论允许两对各自在极点上全分量耦合。若把第二对换成第一对本身，则计算中用到的独立性失效，(8) 不能给出剩余迹。
