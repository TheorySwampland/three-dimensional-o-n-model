# 末表根在短距离的同号比较

**研究推导，待复核。** 沿用[无根圈上换到末表](../duplicate/root.md)的三维零场最近邻单位球面模型、偶周期磁化率端点及极限次序。以下只估计末表根，固定整数 $N\ge3$。把去窗的两条同号边一起从根处分出，就能直接略去该文对 $\nu>3/2$ 的需要，同时允许幂次的迹算子损失。

## 结论

记 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$g_r=G(0,re_1)$。用最大范数，$Q_r$ 为原点半径 $r$ 的盒。取
$$
 \begin{gathered}
   a_r=r^{-3}\sum_{j\in Q_r}G(0,j),\quad
   b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
   B_r=\max_{s\le r}(s/r)^3b_s,\quad \theta_r=B_r/a_r,\\
   p=\limsup_r\log_r(r^3b_r),\quad
   \nu=\limsup_r(-\log_r a_r),\quad
   9/5<\lambda<\min(2,3-p),\qquad d=(\lambda-\nu)_+ .
 \end{gathered}
$$
沿[磁盒和的尺度](../duplicate/lower.md#不要求二荷纪录的尺度)取 $g_R\asymp a_R=R^{-\nu+o(1)}$，$A=\sqrt{a_R}$。在 $Q_{R/32}+Re_1/2$ 上取均匀概率除以 $A$ 作 $w$。给出 $q=|z|^2$ 后读未归一无根角圈 $P$，至少一步。$V$ 为访问点集，$\mathcal D=1\vee\operatorname{diam}V$，$b=q-T(P)$ 是扣除停留后的平方振幅。用 $G_b(u,w)$ 表含实际半径的末表一荷角二点。记 $\int$ 包含初始 $q$ 和给定 $q$ 的无根圈积分，有限图先取体积上极限。

设
$$
 \begin{gathered}
   \mathcal B_k=w_k+\sum_{u\sim k}G_b(u,w),\qquad
       \chi=\frac{8\lambda-15+2|\max(\nu,3/2)-\lambda|}{3}.
 \end{gathered}
$$
若 $\chi>0$，则对每个固定 $0\le\sigma<\chi$、$L\ge1$，有某个 $c>0$ 使
$$
 \boxed{\quad
   \int_{\{V\cap Q_{R/8}\ne\varnothing,\ V\subset Q_{R^L}\}}
         \mathcal D^\sigma\min(1,\mathcal D/R)^2
                        \sum_{k\in V}\mathcal B_k^2
                     \lesssim R^{-c}.
   \quad}                                                           \tag{1}
$$
特别在 $p<9/8$ 时可以取 $\lambda>15/8$，只须 $0\le\sigma<8\lambda/3-5$，无须预先用初图算子限制 $\nu$。

## 同号比较补第一档

写 $\lesssim_*$ 允许任给小幂 $R^\epsilon$。由[起点截断 (1)](../newton/cap.md#在一份固定高度截断起点响应)、$x=\limsup\log_r(r^3 a_r)\ge3-\nu$ 及[端点的盒下界](../../continuity/endpoint.md)，
$$
      (25\lambda-30)/12<\nu\le2,\qquad
                \nu+\lambda>3,\qquad \lambda+2d<3 .
$$
最后一个不等式在 $d>0$ 时用 $3\lambda-2\nu<5-7\lambda/6$。在多项式范围内 $B_l\lesssim l^{-\lambda}$，$\theta_l\lesssim_*l^{-d}$，还用了[两尺度比较](../returnpath/pair.md#两个尺度的比较)。

取二进直径档 $D\le\mathcal D<2D$。先看 $D<R/64$。固定 $k,u$，$u\sim k$，在 (1) 所限且 $k\in V$ 的本档圈上记 $M_t=\int G_b(u,w)^t$。有
$$
 \begin{aligned}
  M_1 &\lesssim_* D^2 B_D^2 \theta_D A,\\
  M_4 &\lesssim_* D^2 B_D^2 \min\{\theta_D^2 A^2,B_R\}.
 \end{aligned}                                                       \tag{2}
$$
除 $B_R$ 选项外正是[两枚真标记及直径内档](../duplicate/root.md#两枚真标记)。具体地在 $k$ 删出步，在距 $k$ 为 $D/8$ 到 $D/4$ 的壳上另删 $y$ 的出步，至少有 $cD$ 个选择。邻点按原搭档移回，保留两条 $k$ 至 $y$ 的边。用角图双角比较
$$
      G_b(u,w)^4\le\widehat{z_u^2\bar z_w^2}_{\,b}\ G_q(w,w)
$$
后 $G_q(w,w)$ 按任意小幂付费，余表两条去窗边与真圈共表。此时 $k$ 处四条边全外接，它们的对端仅有 $y,y$ 及两枚窗标签，故这份指定配对至多为同号矩的固定倍。由[钉点后的同号源 (2)](../reconnect/pin.md#钉点后的同号源)，取公共背景为空，
$$
 \begin{aligned}
    \langle z_k^4\bar z_y^2\bar z_w^2\rangle
      &\lesssim \langle z_k^2\bar z_y^2\rangle
                                \langle z_k^2\bar z_w^2\rangle\\
      &\lesssim_* B_D^2 B_R .
 \end{aligned}
$$
这里 $k$ 与每枚窗标签相隔 $\asymp R$，后一因子由[二荷和两条边 (4)](../returnpath/pair.md#一个二荷及两个局部偶极)及窗总权平方 $1/a_R$ 得到。乘壳位置费 $D^3/(cD)$ 即可。$D$ 有界时先用 $G_b(u,w)\le G_q(u,w)$，只删根的一步，剩下角桥总质量至多一，再按上述估计只留去窗两条边。

取 (2) 两行的 $2/3,1/3$ 次幂相乘。此档 $w_k=0$，只有 $O(R^3)$ 个根。乘 (1) 的权后，上界为
$$
       C_* \min\left\{
         R^{1-2\nu/3}D^{4-2\lambda-4d/3+\sigma},
         R^{1-(\nu+\lambda)/3}D^{4-2\lambda-2d/3+\sigma}
                      \right\}.                                    \tag{3}
$$
后一项在 $D=1$ 有严格负幂，前一项在 $D=R$ 的幂为
$$
              \sigma-\frac{8\lambda-15+2|\nu-\lambda|}{3}
                          \le \sigma-\chi<0 .
$$
当 $\nu>3/2$ 时前一项在 $D=1$ 也给严格负幂。若 $\nu\le3/2$，则在 $D=\sqrt R$ 两项同阶，均给 $R$ 次幂
$$
        3-\tfrac53\lambda+\sigma/2=(\sigma-\chi)/2<0 .
$$
于是总有严格余量。

## 直径不限

对 $D\ge R/64$，把根按 $l\asymp R\vee|k-Re_1/2|_\infty$ 分档，有 $R\lesssim l\lesssim D$。沿用[末表平方和 (4)–(5)](../duplicate/root.md#直径不限根可以落在窗内)，在本页参数内仍有
$$
     \int_{\{P\text{ 在本档}\}}
           \sum_{k\in V\text{ 在本根档}}\mathcal B_k^2
          \lesssim_* R^{4/3} A^{4/3}D^{1-\lambda}
                                        l^{8/3-\lambda-4d/3}.
$$
具体地在 $k$ 处分出 $m=1,2$ 根窗腿，真圈两臂保留，$k$ 付 $\theta_l^{m+1}$，$y$ 付 $\theta_D$。窗标签靠近 $k$ 时改用最近距离 $s$，有 $a_s\theta_s^{m+1}\lesssim_*s^{-\lambda-md}$，由 $\lambda+2d<3$ 可在窗内求和。靠近 $y$ 仅在 $D\asymp R$ 时需要处理，$s^{-d}$ 同样可和。$w_k^2$ 一项仍满足 $\lambda+4d/3+4\nu/3<6$。上式 $l$ 的幂严格正，因为 $\lambda+2d<3$ 且 $\lambda<2$。乘 $D^\sigma$ 并合计 $l$ 后，$D$ 的幂满足
$$
     11/3-2\lambda-4d/3+\sigma
        <11/3-2\lambda-4d/3+(8\lambda-15+2|\nu-\lambda|)/3
        =(2\nu-4)/3\le0 .
$$
故只需计 $D=R$，仍为 (3) 的前一项。这就证完 (1)。

## 允许迹上的损失

在[首次接触的估计 (6)](../duplicate/root.md#从整圈的首次接触到旋转流)中，$\mathcal A=G_q|_V$，$K_{ij}=\mathbb E[s_i^3s_j^3\mid q]$。若对任给的 $\epsilon,M>0$，留在 $Q_{R^L}$ 且至少一步的圈除去 $O(R^{-M})$ 的联合质量后有
$$
         \|\mathcal A\|_{\rm op}^2 \|K|_V\|_{\rm op}
                       \lesssim R^\epsilon\mathcal D^\sigma ,
$$
则由 (1) 得到旋转流矛盾。这里的有界距离估计只用 $\nu+\lambda>3$。对 $|i-j|_\infty>R^{10}$ 的尾部，直接用 $G_q(i,w)G_q(j,w)\le A^{-2}$，初始表两角边及可见色的一条边合成真实三荷，按[逐边逐处](../returnpath/pair.md#结论)及 $\theta_r\lesssim1$ 得 $C_\epsilon r^{-3\lambda+\epsilon}$，其中 $r=|i-j|_\infty$。故尾部至多为 $C_\epsilon R^5R^{10(3-3\lambda+\epsilon)}=o(1)$。其余截断与首碰按所引论证。对 $N\ge4$ 且本页 $p<6/5$ 的范围，$K$ 自身只需[正交块的平方和](../duplicate/orthogonal.md#迹上的平方和)。
