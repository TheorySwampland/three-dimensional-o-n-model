# 磁径向大荷的首项与同列平面压强

**条件定理，推导待复核。** 取[可观测正场方片](cap.md)的三项假设，即自由 XY 临界非零全格距共形磁极限、标准柱曲率一致界和[单盒预测 (P)](../../../ising-to-o-n/work/xy-cft/entropy/grid.md#同一立方体的镜像二次式)。以单位荷旋转生成元定标。[固定谐波与角流](harmonic.md#结论)和[带接触共形性](sphere.md#结论)给同一实际净流的全格距极限 $X$ 及其尺度不变性。因而[平面化学势压强](../insertion/recover.md#连续极限唯一决定热力学曲线)满足
$$
              G(u)=c_*|u|^3,\qquad 0<c_*<\infty,\qquad
            a_*=\sup_u\{u-G(u)\}=\frac{2}{3\sqrt{3c_*}}.
$$
在纯磁径向空间上，$D$ 为伸缩生成元，$L_k$ 为荷 $k$ 的谱底。则
$$
   \boxed{\qquad
          \lim_{k\to\infty} k^{-3/2}L_k
                       =\frac{a_*}{\sqrt{4\pi}} .
          \qquad}                                                  \tag{1}
$$
因此[整数荷的唯一标量底层](../../../ising-to-o-n/work/xy-cft/harmonic.md)与[单位面积平面的大荷主项](../insertion/canonical.md)用相同系数，只差球面积。负荷取共轭。未得到下一阶，也未消除三项模型输入。下界由[多尺度球壳](rung.md#结论)。以下只证上界。

## 同一轴向的柱

写平面坐标 $y\in\mathbb R^2$，法向时间 $t$。取
$$
    C(t,y)=\frac{(2y,|y|^2+t^2-1)}{(1-t)^2+|y|^2},\qquad
       \omega(y)=\frac{2}{1+|y|^2}.
$$
这是球反演复合平移、等距与伸缩，送 $t=0$ 到单位球面。于是
$$
  \log|C(t,y)|=\frac12\log\frac{(1+t)^2+|y|^2}{(1-t)^2+|y|^2}
                  =\omega(y)t+O(t^3),\qquad
          \int_{\mathbb R^2}\omega(y)^2dy=4\pi .                   \tag{2}
$$
以下只用平面上的有限正方形，先不靠近无穷远。

固定 $0<\eta<1/10$ 和有限正方形 $U$。按有限正方网格等分为小正方形 $U_j$，令 $\omega_j=\min_{U_j}\omega>0$，置
$$
     B_U=\frac{\sum_j |U_j|\omega_j^2}{(1+2\eta)^2}.
$$
固定大整数 $K$，每根柱荷数 $q=K^2$。另固定 $H>10K/\eta$。取 $\rho\downarrow0$，径向传播时间 $\tau=H\rho$。在 $U_j$ 内沿正方网格摆放方片，横向格距、方片边长、两片时间分别为
$$
  (1+2\eta)w_j,\qquad w_j=\frac{K\rho}{\omega_j},\qquad
          t^\pm_j=\pm\frac{(1+\eta)H\rho}{2\omega_j}.
$$
只取宽度 $(1+2\eta)w_j$ 的完整网胞。在每片中心取宽度 $(1+\eta)w_j$ 的开立方。由 (2)，任意下立方的闭包在 $\log|C|<-\tau/2$ 内，上立方的闭包在 $\log|C|>\tau/2$ 内。确实下片向平面一侧的最近时间绝对值至少为
$$
            (1+\eta)(H-K)\rho/(2\omega_j),
$$
$(1+\eta)(H-K)>H$ 留出固定比例的余量，足以支付 $O_U(\tau^3)$。全部盒可先从 $t=0$ 切开，再沿 $U_j$ 的分割和各自网格递归切开。设柱数为 $m$，总荷 $k=mq$，则
$$
             k\rho^2\longrightarrow B_U.                          \tag{3}
$$
这里每个 $U_j$ 至多损失 $O_{U_j,K}(\rho^{-1})$ 个贴边胞。由此构造，全部柱都沿原格的一根轴，不需把小区域内的原格侧壁各自旋转到球面法向。

## 每份截面读同一密度

先固定上述几何及 $\rho>0$，送格距倒数 $R\to\infty$。对 $U_j$ 的柱在[自由截面的首能量公式 (1)](../insertion/canonical.md)中用
$$
        R_j=R\rho/\omega_j,\qquad
        W_{j,R}\sim K R_j,\qquad n_{j,R}\sim(1+\eta)H R_j .
$$
故
$$
       \limsup_{R\to\infty}
                    \frac{R_j E_q^{\rm fr}(W_{j,R})}{K^2}
                      \le a_*+\delta_K,\qquad \delta_K\to0.        \tag{4}
$$
说明 (4) 中的次序。宽度取到 $K R_j$ 的最近整数，式左端只依赖 $K$ 的可能上极限，因为 $\rho/\omega_j$ 为固定正数，$R$ 用全格距。若 $K\to\infty$ 时仍能超过 $a_*$ 固定余量，取对角列令 $R_j\to\infty$、$W_{j,R}/R_j\sim K$。此时 $R_j^2 q/W_{j,R}^2\to1$，由自由截面公式及化学势曲线在紧集上一致收敛，左边沿此列趋于 $a_*$，矛盾。这里共轭的最优源留在共同紧集，只要用极限三次式在足够大的固定源处的差商和凸性。式 (4) **没有**断言对某个固定宽度 $K$，柱能量的全部聚点必相同。

将 (4) 代入[正场方片比较 (4)](cap.md#任意多根平行柱)，
$$
       H\rho L_k
           \le m C/\eta^2 + k(1+\eta)H(a_*+\delta_K).
$$
故按 (3)，
$$
      \limsup_{\rho\downarrow0}\frac{L_k}{k^{3/2}}
        \le \frac{1}{\sqrt{B_U}}\left\{
                 \frac{C}{K^2 H\eta^2}+(1+\eta)(a_*+\delta_K)\right\}.
$$
取 $\rho=1/N$，所得整数 $k_N\sim B_U N^2$。由[荷谱底凸性](../../../ising-to-o-n/work/xy-cft/convex.md)，$L_k$ 在正半轴不减。对任一充分大整数，可用首次到达或超过它的 $k_N$ 从上逼近，相对误差趋零。于是上式左边可换成全部整数的上极限。

令 $H\to\infty$、$K\to\infty$，细分 $U$、放大 $U$ 至整个平面并送 $\eta\downarrow0$。则 $B_U\to4\pi$，得 (1)。

## 相邻跃迁和荷的对偶

由凸性，以 $(1\pm\epsilon)k$ 附近的割线夹住离散一阶差分，再送 $\epsilon\downarrow0$，有
$$
            L_{k+1}-L_k\sim \frac{3a_*}{2\sqrt{4\pi}}\sqrt k .
$$
将 (1) 在大荷处用上下两个略改系数的幂控制，小荷取固定有限表，其贡献至多为线性，得
$$
         \lim_{u\to\infty}u^{-3}
              \sup_{k\in\mathbb Z}(u k-L_k)=4\pi c_* .
$$
最大化的任意 $k$ 满足 $k/u^2\to12\pi c_*$，由上式的凸差商即可。这里是径向首能量的共轭，没有把含所有激发态的热迹替换为其首项。
