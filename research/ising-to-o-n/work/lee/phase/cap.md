# 块内增强的行列式上界

在任意有限铁磁 XY 图上，取互不相交、各含 $N$ 个点的 $q$ 个块 $C$，并集为 $U$。记零场下的增压为
$$
 \mathcal P(\lambda)=\log\left\langle
 \exp\left(\frac\lambda{2N}\sum_C\left|\sum_{i\in C}s_i\right|^2\right)
 \right\rangle_0 .
$$
这项包括自乘常数。取每个活跃点同一纵场 $k>0$，其余为零，记这一源向量为 $a=k\mathbf1_U$。沿用[正场切线](tangent.md)中的 $P(a),m_a,K_a,D(a)=P(a)-a^{\mathsf T}m_a/2$。定义块矩阵
$$
 G_{CD}=\frac1N\sum_{i\in C,\ j\in D} K_a(i,j).
$$
假定有 $0<\delta<1$ 使得
$$
 \frac{\lambda}{N}\sum_{i\in C}m_a(i)\le (1-\delta) k
 \qquad\text{对每个块 }C.                                         \tag{1}
$$
置 $x=N\delta^2 k^2/(8\lambda)$。则
$$
 \boxed{\quad
 \mathcal P(\lambda)\le D(a)-\log\det(I-\lambda G)
                  +\frac{4q}{\delta x}e^{-x}.
 \quad}                                                             \tag{2}
$$
$G$ 为非负元的半正定矩阵，且 (1) 正是 $\lambda G$ 的行和至多 $1-\delta$，因为 $K_a a=m_a$。尤其行列式严格正。这里不要求横向平移对称、周期排列或等距层。

## 任意方向的受限切线

在各点施加二维向量场 $f_i$，相应对数增压记为 $P_{\rm vec}(f)$。若 $|f_i|\le a_i$，则
$$
 P_{\rm vec}(f)\le D(a)+\tfrac12\sum_{i,j} K_a(i,j) f_i\cdot f_j .       \tag{3}
$$
确实，在每个点拆成一对相反方向的标签，场强分别为 $(a_i+|f_i|)/2$ 和 $(a_i-|f_i|)/2$。合向量正好是 $f_i$，全部对齐则变回场 $a$。将[任意多端角弦长下界](../../embedding/phase.md)用于这些标签，配分的对数损失至少为
$$
 \tfrac12\sum_{i,j}K_a(i,j)(a_i a_j-f_i\cdot f_j).
$$
同点两个标签之间也须计入。用 Ward 得 (3)。对同方向非负源，[正场切线](tangent.md)可去掉幅度限制。本证明未在一般方向去掉这一限制。

用独立的二维中心高斯向量 $f_C$，每个坐标方差 $\lambda/N$，并令 $f_i=f_C$ 于 $C$，其它点为零。则 $e^{\mathcal P(\lambda)}=\mathbb E e^{P_{\rm vec}(f)}$。令
$$
 Z(r)=\mathbb E\left[e^{P_{\rm vec}(f)}
                  \mathbf1_{\{|f_C|\le r\ \forall C\}}\right].
$$
对 $r=k$，先用 (3)，再撤掉指示，高斯积分给出
$$
 Z(k)\le e^{D(a)}\det(I-\lambda G)^{-1}.
$$
两套坐标给出的指数分别为 $-1/2$。

## 所有半径的共同截断

固定 $r\ge k$，在对 $Z(r)$ 求导时仅看其中一个块达到上限的项。固定该块的角度和所有其余块的向量，后者的模至多为 $r$。在这个块上令模为 $s\le r$，对数增压记成 $L(s)$。由[任意实偏移的逐边比较](rayleigh.md#任意偏移的比较)，先把各块方向变为相同，再把模都增到 $r$，得
$$
 L'(s)\le\sum_{i\in C}m_{r\mathbf1_U}(i)
 \le N(1-\delta)r/\lambda .
$$
最后一步因 $m_{r\mathbf1_U}(i)/r$ 随 $r$ 不增，这是 Ward 和横向核随非负场下降。令 $g(s)=L(s)-Ns^2/(2\lambda)$。于是
$$
 g'(s)\le-\frac{N\delta r}{2\lambda},
 \qquad (1-\delta/2)r\le s\le r.
$$
对 $s\in[(1-\delta/2)r,(1-\delta/4)r]$ 有 $s\ge r/2$ 和 $g(s)\ge g(r)+N\delta^2 r^2/(8\lambda)$，所以
$$
 \frac{r e^{g(r)}}{\int_0^r s e^{g(s)}\,ds}
 \le\frac8{\delta r}\exp\left(-\frac{N\delta^2r^2}{8\lambda}\right).
$$
这对每组固定数据都成立，径向积分中的 $s$ 已计入。对其它变量积分，再对可能达到上限的块求和，得到 $Z'(r)/Z(r)$ 至多为右侧乘 $q$。因此
$$
 \mathcal P(\lambda)-\log Z(k)
 \le \frac{4q}\delta\int_x^\infty e^{-u}\frac{du}u
 \le\frac{4q}{\delta x}e^{-x}.
$$
这证明 (2)。只控制截断后的条件导数，未假设半径独立，也不要求逐块坏事件概率在无限体积可求和。

## 多个平面的应用

各活跃面分成边长 $b$ 的方块，$N=b^2$。记 $Y_b$ 为全格零场面内半边长 $b$ 方片上的点积和。图取自由子图，保留原有耦合。由 $K_a(i,j)\le G_0(i,j)/2$（此处 $G_0$ 为零场点积），有 $\operatorname{tr}G\le q Y_b/2$。对 $0\le y\le1-\delta$，$-\log(1-y)\le y\log(1/\delta)/(1-\delta)$，故
$$
 \frac{\mathcal P(\lambda)}{qN}
 \le \frac{D(a)}{qN}
 +\frac1{b^2}\left[
 \frac{\lambda Y_b}2\frac{\log(1/\delta)}{1-\delta}
 +\frac{4e^{-x}}{\delta x}\right].                                    \tag{4}
$$
行列式项只使用同块的横向和，适用于多层或两层都不规则的情形。式 (1) 可通过向无穷周期阵列增层、增边并用 Ginibre 控制各块磁化来验证。若该阵列间隔 $l$，只需 $\lambda m_l(k)\le(1-\delta)k$，其中 $m_l(k)$ 是按自由穷竭的活跃点磁化。

相比[逐块棋盘上界](comb.md)，此处可以使用层数任意的真实有限几何，同时保留全部活跃块之间的横向谱。式 (2) 仍含总的 $D(a)$，单独将它用于两组增强的共同压强会保留各组本身的贡献，尚不足以得到混合压强的 $O(l^{-2})$ 上界。

## 无需截断的有限图多变量鞍点

若允许每个辅助场有一项对数损失，可以直接给出两组增强的混合压强夹逼。以下甚至允许块相交、各列不同。设有 $q$ 列非负权 $U=(u_{iC})$，定义
$$
 \mathcal P_U=\log\left\langle
 \exp\left(\frac12\sum_C\left|\sum_i u_{iC}s_i\right|^2\right)
 \right\rangle_0 ,\qquad
 \Phi_U(r)=P(Ur)-\tfrac12\|r\|^2,\quad
 F_U=\max_{r\ge0}\Phi_U(r).
$$
这里 $U$ 改指权矩阵。令 $R_C=\sum_i u_{iC}$，则
$$
 \boxed{\quad
 0\le\mathcal P_U-F_U\le
 E_U:=\sum_C\big[1+\log(2+R_C^2)\big].
 \quad}                                                             \tag{5}
$$
等强块为 $u_{iC}=\sqrt{\lambda/N}\,\mathbf1_{i\in C}$，于是 $R_C^2=N\lambda$。没有反射或棋盘假设。

下界用 $|z|^2/2\ge r\operatorname{Re}z-r^2/2$ 逐列代入。上界取正向量 $a$ 使
$$
 \Phi_U(a)+2\sum_C\log a_C
$$
最大。因 $P(Ua)\le\sum_C R_C a_C$，在正象限内存在极大点，且离开所有坐标零面。令 $B=U^{\mathsf T}K_{Ua}U$，由驻点方程和 Ward 有
$$
 (Ba)_C=(U^{\mathsf T}m_{Ua})_C=a_C-2/a_C\in[0,R_C].
$$
特别 $2\le a_C^2\le R_C^2+4$，上界用 $a_C R_C\le(a_C^2+R_C^2)/2$。由[正场切线](tangent.md)及 $B$ 对称逐项非负，
$$
 \begin{aligned}
 P(Ur)&\le D(Ua)+\tfrac12 r^{\mathsf T}B r
 \le D(Ua)+\tfrac12\sum_C\frac{(Ba)_C}{a_C} r_C^2,\\
 D(Ua)&=\Phi_U(a)+q.
 \end{aligned}
$$
第二个不等式取 $2r_Cr_D\le (a_D/a_C)r_C^2+(a_C/a_D)r_D^2$。对每列引入独立标准二维高斯场。给定模 $r_C$，配分由所有场同向的配分支配，直接对各边、各列场分开用非负 Fourier 系数即可。因每列的径向概率是 $r_C e^{-r_C^2/2}dr_C$，上述逐坐标二次上界给
$$
 \mathcal P_U\le\Phi_U(a)+q+\sum_C\log(a_C^2/2).
$$
这证明 (5)。可在具体模型中保留 $a_C$ 的实际值代替 $R_C$。

## 两组增强之间

写 $U=[V,W]$，取 $b,c$ 分别达到 $F_V,F_W$，取 $(e,f)$ 达到 $F_U$。这些最大值由至多线性增长的增压减去二次罚项得到。记 $D_{\rm mix}(h,k)=P(h+k)-P(h)-P(k)$。有
$$
 \boxed{\quad
 D_{\rm mix}(Vb,Wc)-E_U\le
 \mathcal P_U-\mathcal P_V-\mathcal P_W
 \le D_{\rm mix}(Ve,Wf)+E_U .
 \quad}                                                             \tag{6}
$$
确实，$F_U-F_V-F_W$ 的上下界分别取各自和共同的极大点，并用 (5) 及 $E_V+E_W=E_U$。这里左式读取两组单独优化后的场，右式读取合并后共同优化的场。不需在两者间作逐项比较。对真实铁磁边，不含自乘的版本也因自乘常数在混合项中严格消去而成立。

若每组是面积 $M$ 的平面，均分边长 $b$ 的块、行和参数 $\lambda$，则 (6) 按面积除后的误差至多 $2[1+\log(2+b^2\lambda)]/b^2$。因此在 $b^2s_n\gg 1+\log(2+b^2\lambda)$ 时，可以把正比例的块间混合压强转成同一有限几何上的共同鞍点场混合压强。这里的对数损失与[直接释放角度](../../ising-i/local.md)的误差不同。若 $n^2s_n$ 极慢发散，不能据此保证存在满足此条件的 $b=o(n)$。

## 无加性损失的混合上界

若可直接使用增强图的二点量，则 (6) 的上界可换成一条无加性损失的估计。仍令 $U=[V,W]$，写 $\langle\cdot\rangle_U$ 为施加两组增强后的自旋期望。对每列取
$$
 a_C^2=2+\left\langle\left|\sum_i u_{iC}s_i\right|^2\right\rangle_U ,
 \qquad a=(a_V,a_W).
$$
则
$$
 \boxed{\quad
 \mathcal P_U-\mathcal P_V-\mathcal P_W
 \le 4\log(2)\,(V a_V)^{\mathsf T}K_{Ua}(W a_W) .
 \quad}                                                             \tag{7}
$$
对于每块大小 $N$ 的等强增强，右侧使用的块纵场大小 $v_C$ 满足
$$
 v_C^2=2\lambda/N+\lambda^2
 \left\langle\left|N^{-1}\sum_{i\in C}s_i\right|^2\right\rangle_U .
$$
这使得 (7) 只需原增强模型的块二阶矩，即使块之间不独立也成立。也可把任一 $a_C$ 增大，例如改用 $\sqrt{2+R_C^2}$。

**证明。** 用 (5) 中各列的标准二维高斯向量，写 $r_C$ 为它们的模，$\mu$ 为这些模的独立先验。给定各模而对各角作独立平均，分别记全部增强、只施加第一组及只施加第二组的归一化配分为 $Z_U^\circ(r),Z_V^\circ(r_V),Z_W^\circ(r_W)$。以 $Z_U^\circ(r)$ 重加权 $\mu$ 并归一化得联合径向分布 $\nu$。于是
$$
 \begin{aligned}
 \mathcal P_U-\mathcal P_V-\mathcal P_W
 &=-\log\mathbb E_\nu
 \left[\frac{Z_V^\circ(r_V)Z_W^\circ(r_W)}{Z_U^\circ(r)}\right]\\
 &\le \mathbb E_\nu\log\frac{Z_U^\circ(r)}
                              {Z_V^\circ(r_V)Z_W^\circ(r_W)}
 \le \mathbb E_\nu D_{\rm mix}(V r_V,W r_W).
 \end{aligned}
$$
末步把每列角看成新增自旋，边强度为 $u_{iC}r_C$。把各列辅助点按两组分别归属，给辅助点加趋于无穷的同向场。两组混合增压由 Ginibre 不减。原来没有接边的辅助点在所有配分中都保留，固定时的常数自动消去。另一方面给定自旋时，联合律中的高斯向量只是均值平移到 $\sum_i u_{iC}s_i$，故 $\mathbb E_\nu r_C^2=a_C^2$。

写 $T(r)=(V r_V)^{\mathsf T} K_{Ur}(W r_W)$。由[两源压强比较](angle.md)，最后的期望至多为 $2\log(2)\mathbb E_\nu T(r)$。取 $b_C=\max(r_C,a_C)$。先由[角曲率单调性](rayleigh.md)提高两组标签边强度，再用横向核随非负场下降，得
$$
 T(r)\le T(b)\le (V b_V)^{\mathsf T} K_{Ua}(W b_W).
$$
固定矩阵 $V^{\mathsf T}K_{Ua}W$ 的所有元非负，而 $\mathbb E_\nu b_C^2\le 2a_C^2$，故逐对使用 Cauchy 即得 (7)。

这个估计避免了块数乘对数的损失。当混合增压至少为面积乘 $cs_n$ 时，(7) 说明只用块均方磁化确定的纵场仍有同阶角曲率下界。尚缺对此场强下曲率的独立上界。由于纵场随块自身的关联自适应变化，直接把所有块磁化的模放大到一会失去这一点。

## 从未增强的图控制均方磁化

令 $K_0$ 为原图零场横向核，$B_0=U^{\mathsf T}K_0U$。式 (7) 中的实际向量满足逐项不等式
$$
 a_C^2\le 2+2(B_0)_{CC}+[(B_0 a)_C]^2.                               \tag{8}
$$
确实，在上述联合律中给定各高斯向量，以新增同点对耦合的导数读取自旋点积，由[实偏移比较](rayleigh.md)将所有角度先对齐。对齐后点积至多为 $2K_0(i,j)+m_{Ur}(i)m_{Ur}(j)$，用[正场纵横比较](../response.md)即可。以 $u_{iC}u_{jC}$ 求和，再对联合律取期望。由 $m_{Ur}\le K_0Ur$ 及 $L^2$ 三角不等式得 (8)。

若只有两张间隔 $l$ 的面，等强不交方块大小 $N=b^2$，取任意 $1\le j<l$。可在求均值时先固定以该点为中心的半边长 $j$ 盒外为零角。由正场次可加性，磁化至多为正边界中心磁化 $W_j^+$ 加盒内同面场按 $K_0$ 的行响应。对径向律取 $L^2$ 范数，该点至多为 $W_j^++Y_j\max_C v_C/2$。代回前段的平方估计，得
$$
 (1-\lambda Y_j/2)\max_C v_C
 \le \sqrt{\lambda(2+\lambda Y_b)/N}+\lambda W_j^+ .
$$
由 (7) 再用远壁单臂支配，若每面有 $M$ 个活跃点，
$$
 \frac{\mathcal P_U-\mathcal P_V-\mathcal P_W}M
 \le 4\log(2) W_j^+\max_C v_C .
$$
这直接作用于两组块增强，无需按时间复制成无限等距阵列。这里有限图取原格自由子图，$Y_j,Y_b$ 在未增强全格中读取。
