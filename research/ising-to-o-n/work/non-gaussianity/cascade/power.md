# 同向普通磁场支配齐次振幅场

**研究推导，待复核。** 三维最近邻铁磁球面，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，或任一 $m_\beta=0$ 的正温度参数。两块色空间 $A,B$ 维数 $d,e$ 各至多二，$q_i=|P_A s_i|^2-d/N$。对[齐次二次场的响应](field.md#齐次响应)有
$$
            \boxed{\qquad
                  \mathcal M(u)\le C u^{2/125},\qquad 0<u\le1 .
                 \qquad}                                             \tag{1}
$$
这里不使用 W。对每个固定有限 $N\ge3$ 和不受块维数限制的非平凡分解，另有 $C_N u^{1/125}$ 版本，见末节。

## 有限图的随机支配

取任意有限零场球面铁磁图，$d,e\in\{1,2\}$，在第一块取实轴 $X$。若 $0\le h_i\le1$，$u_i\le c h_i^2$，$c>0$ 为绝对小常数，则按 $\exp(\sum u_i q_i)$ 增权的振幅表，在随机序下不高于按 $\exp(\sum h_i X_i)$ 增权的振幅表。

令 $r_i=|P_A s_i|^2$，给定 $r$，$X_i=\sqrt{r_i}\,\sigma_i^1$，$\sigma_i$ 在第一块单位球面上。第一块角配分 $Z_A(r;h)$ 的边作用为
$J_{ij}\sqrt{r_i r_j}\,\sigma_i\cdot\sigma_j$，场为 $h_i\sqrt{r_i}\,\sigma_i^1$。用比值
$$
                     L_h(r)=Z_A(r;h)/Z_A(r;0).
$$
在 $0<r_i<1$，
$$
 \begin{aligned}
   \partial_{r_i}\log L_h(r)
       &\ge \frac{h_i}{2\sqrt{r_i}}
                       \langle \sigma_i^1\rangle_{r,h}\\
       &\ge \frac{h_i}{2\sqrt{r_i}}
               \frac{\int \sigma^1 e^{h_i\sqrt{r_i}\sigma^1}\,d\sigma}
                         {\int e^{h_i\sqrt{r_i}\sigma^1}\,d\sigma}
        \ \ge\ c h_i^2 .
 \end{aligned}                                                       \tag{2}
$$
第一步求导的其它项是普通边的期望差乘非负系数，不加场时各边期望较小。第二步删除普通边。两步均由 Ising 的 Griffiths 或 XY 的圆周 Ginibre，沿同一轴的非负场接到一个公共幽灵点即可。末步将分子按反号对称写成双曲正弦积分，至少为 $h_i\sqrt{r_i}/d$，分母至多为 $\mathrm e$，故可取 $c=1/(4\mathrm e)$。

因此 $L_h(r)e^{-\sum u_i q_i}$ 逐坐标不减。按二次场倾斜后的振幅仍有[格条件](../../os/vector/cluster.md#振幅单调差与正链权)，故由 FKG 得所称支配。比较负场时把两块交换。

## 由状态方程控制一点振幅

在偶周期图令所有 $h_i=h=\sqrt{u/c}$，先只用 $u\le c$。用 (2) 在每点比较，得到
$$
   0\le P_L'(u)\le \mathbb E_{L,h}q_0
          =\frac eN \mathbb E_{L,h}(X_0^2-Y_0^2),
$$
其中 $Y$ 是第二块中的任一实轴，末步用正交补内的旋转对称。固定 $h>0$ 取热力学极限。记 $M_\beta(h)$ 为普通场磁化，$a(h)=\nu_{\beta,h}(X_0^2-Y_0^2)$。由[横向平方和与状态方程 (1)](../../uniform-phase-diagram/ordering/bubble.md#结论)，
$$
       0\le a(h)\le C h^{1/36} M_\beta(h)^{19/36}
                  \le C h^{4/125} .
$$
这里 $a(0)=0$ 由零磁化时唯一平移不变 Gibbs 态得到。按凸性 $P'_+(u)$ 由 $u$ 到 $2u$ 的割线上控，而割线在有限图至多为 $P'_L(2u)$，所以 $P'_+(u)\lesssim u^{2/125}$。将 $q$ 换成 $-q$，同样得到负向界，离零有正距时用有界性。这证明 (1)。

## 对逐面试验的后果

对[稀疏厚尾的必要条件 (3)](field.md#与厚尾合用)，现在无须另加压强正则性假设。取 $\delta,\xi<(2/125)/100$ 和足够小的 $\eta$。若 $D/\tau,\tau\to0$，则可要求出现厚尾的档满足
$$
                         vR\ge R^{1/250}.
$$
此前 (3) 中的 $h_R$ 也可换成 $R^{-1/2+2\eta}$。真实噪声的总精度上界 $C R^{-1+2\eta}$ 仍使超出该阈值的概率比任意负幂都小。

## 不限制块维数的压强界

对任意固定 $N\ge3$，不要求 $d,e\le2$，选第二块一根轴作隐藏方向，第一块平方和只读可见投影。以 $F=\tfrac12\sum_i q_i$ 用[可见投影扰动的压强 (2)](../../uniform-phase-diagram/center/pressure.md#结论)，梯度和 Hessian 的上界均为一，零场中心化项为零。按[状态方程的指数替换](../../uniform-phase-diagram/ordering/bubble.md#二导数和积分)可取 $\alpha=1/125$。故热力学极限中 $P(\pm u)\le C_N u^{1+1/125}$，再用割线得 $\mathcal M(u)\le C_N u^{1/125}$。这里没有推出任意分量下的振幅格条件或随机支配。
