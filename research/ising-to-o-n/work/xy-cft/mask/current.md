# 有外框时两张相邻板的双向条件增量

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)、[固定剂量正场检验 U](../winding/replace.md)，$q=2\Delta\in(1,3/2)$。用[两板分解](../membrane/plane.md#有框版只剩相邻对)的同一张平稳正精度表和法向 $e$，令 $x\in\mathbb R^2$ 为切向坐标，$z$ 为沿 $e$ 的坐标。下文保留外框，消去两端的得分，仅需远离各个源板检验两向条件增量。外框在条件内不能单独删除。

## 先把探针放到板上

取法向投影互离的磁窗词
$$
              F=\prod_{j=1}^n\Phi(f_j),\qquad
        f_j(x,z)=a_j(x)w_j(z),\qquad
        L(F)=\left.\partial_t E\prod_j\Phi_t(f_j)\right|_{t=0}.
$$
$\Phi_t$ 取 $K_e$ 运动，$a_j$ 是支在 $(-1,1)^2$ 的双色实光滑窗，$w_j$ 支在 $(-1,1)$ 内互离的闭区间 $I_1<\cdots<I_n$，均可假定非负且积分为一。若对每个这种词有 $L(F)=0$，则全部分离磁核共形。确实可用缩小的乘积窗检测任一各高度互异的构形，连续性、相似换元及[微分式的积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)给出结论。$n=1$ 时反号已给零，以下取 $n\ge2$。

固定 $0<\eta<1$。另取小正数 $\tau,\sigma$ 使
$$
 \sigma<1-\eta,\qquad
 \sigma/2<(q-1)\tau,\qquad
 \tau+\sigma/2<\eta(1-\Delta)/2 .
$$
$N$ 取二幂，$L=2^{\lfloor(1-\eta)\log_2 N\rfloor}$，$M=N/L$，$R=2^{\lceil(1+\tau)\log_2 N\rceil}$，$h=N^\sigma$。在 $Q_{4R}$ 读宽 $h$ 的六面内框 $H$，另读中心高 $iL$、半厚 $h$ 的各张板 $A_i$，切向范围为整盒，扣掉已在 $H$ 的部分。只读 $-m\le i\le m$，$m=R/L$。公开计划始终放入 $H$。令 $Y$ 为给定计划的全部逐点报告，$Y=\sqrt b\,\Phi+W$。

独立地给第 $j$ 腿选整数 $k_j$，概率正比于 $w_j(k_j/M)$，每个整数的概率为 $O_F(M^{-1})$，下文以 $E_k$ 表此选取的平均。给定这些位置，取板内探针
$$
  U_{j,i}=Y\left(\frac{N^{\Delta-2}}{2h\sqrt b}\,
             a_j(x/N)\mathbf1_{|z-iL|<h}\right),\qquad
               U=\prod_j U_{j,k_j}.
$$
间距保证 $k_1<\cdots<k_n$。对 $S=S_{H A_{[-m,m]}}$ 有
$$
                   E_k E[S U]=N L(F)+O_F(h+N/M).                   \tag{1}
$$
确实每腿的白噪声范数至多 $C_F N^{\Delta-1}h^{-1/2}$。磁部分是两维面迹的法向平均，各固定阶范数一致有界，见[低维迹](../normalization.md#由格点直接取低维磁迹)。同一乘积中各腿的白噪声相互独立。给定计划，对实际报告均值求导得到信号乘积的 Ward 导数。此处各法向区间互离，$K_e$ 在 $N$ 单位下额外付 $N$，分离核及其导数在所用紧集光滑。用中心高度代替法向平均的误差为 $O_F(h)$，再用 Riemann 和恢复各 $w_j$ 即得 (1)。

## 只用共同外框与本板

置 $B_i=(H,A_i)$，$T_i=S_{B_i}$，$J_i=S_{B_i B_{i+1}}$，
$$
               D_i=J_i-T_i,\qquad \widetilde D_i=J_i-T_{i+1}.
$$
$E[D_i\mid B_i]=E[\widetilde D_i\mid B_{i+1}]=0$。注意若减去**两张**单板得分，$J_i-T_i-T_{i+1}$ 给定 $B_i$ 的条件均值为 $-E[T_{i+1}\mid B_i]$，一般不消失。加回单独的 $S_H$ 也只去掉该式的框投影。

对每条缝 $i,i+1$，$-m\le i<m$，设
$$
        U^-_i=\prod_{k_j\le i}U_{j,k_j},\qquad
        U^+_i=\prod_{k_j>i}U_{j,k_j}.
$$
对这一条缝写
$$
  f_a=E[U^-_i\mid B_a],\qquad g_a=E[U^+_i\mid B_a],
                          \qquad a=i,i+1 .
$$
这四个符号每条缝重置，跨过探针时左右乘积改变。记 $\Delta f=f_{i+1}-f_i$，$\Delta g=g_{i+1}-g_i$。对某个 $\delta>0$ 有
$$
 \boxed{\begin{aligned}
      N L(F)&= E_k\sum_i E[D_i f_i\,\Delta g]+O_F(N^{1-\delta})\\
            &=-E_k\sum_i E[\widetilde D_i\,(\Delta f)g_{i+1}]
                                               +O_F(N^{1-\delta}).
 \end{aligned}}                                                     \tag{2}
$$
第一行在 $i\ge k_n$ 为零，第二行在 $i<k_1$ 为零。还可以在两行同时略去距任一选定 $k_j$ 至多 $M^{1/10}$ 的所有缝，必要时减小 $\delta$。这使检验可以避开所有源板的邻域。

**证明。** 由[外框与中面分隔](../membrane/plane.md#有框版只剩相邻对)，对每个 $i$ 有
$$
 \begin{aligned}
      I(A_{<i}:A_{>i}\mid B_i)&=O(N^{-\infty}),\\
   S_{H A_{\le i+1}}-S_{H A_{\le i}}&= D_i+O_{L^p}(N^{-\infty}).
 \end{aligned}                                                       \tag{3}
$$
只在 $[-m,m]$ 读取时仍可用原来的闭长方体中面，底面和侧面在框中，上面在本板中。$R$ 是 $h$ 的固定幂上界，面积损失及整次得分矩仍可吸收。第一式同时取全部后板，只用外端私有处理；第二式有反向版本。由[投影比较 (3)](../paths/increment.md#真角之间只比较局部量)，
$$
         E[U\mid B_i,B_{i+1}]= f_i g_{i+1}
                                          +O_{L^p}(N^{-\infty}).    \tag{4}
$$
先在 $B_i$ 上给全部后板，$U^-_i$ 的条件均值仍为 $f_i$ 到上述误差。再投影至 $B_i,B_{i+1}$，对 $U_i^+$ 用 $B_{i+1}$ 的反向结论。这里只用固定阶矩及 Hölder，未按每份报告取条件核上确界。相同论证亦给
$$
       E[g_{i+1}\mid B_i]=g_i+O_{L^p}(N^{-\infty}),\qquad
       E[f_i\mid B_{i+1}]=f_{i+1}+O_{L^p}(N^{-\infty}).             \tag{5}
$$

在 (3) 向前求和，得到 $E[S U]=E[T_{-m}U]+\sum_i E[D_i f_i g_{i+1}]+O(N^{-\infty})$。因 $f_i g_i$ 为 $B_i$ 可测，得第一行的差。反向同理。端点 $T_{-m}$ 和 $T_m$ 的四阶范数由[薄壁信息](../membrane/area.md)至多为 $C R\sqrt h$。探针与端点无共用噪声，给定场及计划平均这些探针后不含计划，故[内端偶部估计](../separated/spectrum.md#直接插值行列式)给
$$
       |E[T_{\pm m} U]|\le C_F R\sqrt h\,(N/R)^q=o(N)
$$
且有正幂余量。奇数腿直接按内部反号。于是 (1) 给 (2)。第一行只要 $U^+_i=1$ 就严格为零，第二行对 $U^-_i=1$ 同理。反过来，将第一行在第一源板之前的全部和直接删去，会留下 $T_{k_1}$ 的配对。该板和外框仍在同一得分中，不能用无框单板的估计。

## 平方和与靠源的缝

对每一固定位置表，
$$
    \sum_i\big(\|\Delta f\|_2^2+\|\Delta g\|_2^2\big)\le C_F,
       \qquad
    \sum_i (\|D_i\|_2^2+\|\widetilde D_i\|_2^2)
                                      \le C R^2(1+m)h .             \tag{6}
$$
第一式将缝分成至多 $n+1$ 段，每段中左右乘积固定，按 (5) 展开平方即可望远镜。第二式由 (3) 中的真实得分鞅正交及[薄壁信息](../membrane/area.md)，逐项也有 $\|D_i\|_p+\|\widetilde D_i\|_p\le C_p R\sqrt h$。第一式同样适用于只保留指定部分源板的乘积。

令 $d=\lfloor M^{1/10}\rfloor$。对 $|k-i|\le d+1$ 有
$$
             \|U_{j,k}-U_{j,i}\|_p
                         \le C_{F,p}((d+1)/M)^{1-\Delta}.             \tag{7}
$$
白噪声单独的代价已是 $O_F(N^{\Delta-1}/\sqrt h)$。磁部分先比较单位坐标中法向相距 $v$ 的两面。二次方差用
$$
     \int_{\mathbb R^2}
       \big(|y|^{-q}-(|y|^2+v^2)^{-q/2}\big)\,dy=C_q|v|^{2-q}
$$
乘两切向测试的固定上界，因 $0<q<2$ 而收敛。对面厚度作相同平移再平均即可。高矩直接用[有号源的真二点上界](../smoothing/signed.md#原格有号源的真协方差型上界)传至磁极限，这里固定剂量正场检验已给[标准柱曲率界](../surface/warm.md)。

先估计 (2) 第一行中 $|i-k_j|\le d$ 的部分，固定其它源板编号。若 $k_j\le i$，$g_i,g_{i+1}$ 不读该腿。若 $k_j>i$，分别把 $g_a$ 内的 $U_{j,k_j}$ 改为 $U_{j,a}$，$a=i,i+1$，提到条件期望以外。由 (7)、其余腿的高矩及条件 Jensen，两项在二阶至多改变 $C_F((d+1)/M)^{1-\Delta}$。取一次差后，$U_{j,i+1}-U_{j,i}$ 那项也有此界。故若去掉该腿后两边未来预测的差写成 $\Delta g_*$，有
$$
  |E[D_i f_i\Delta g]|
     \le C_F R\sqrt h\left(\|\Delta g_*\|_2+
                                       ((d+1)/M)^{1-\Delta}\right).
$$
这里对 $D_i,f_i$ 以及提出的单腿可各用六阶。$\Delta g_*$ 在给定其它编号后只依赖 $i$。因 $k_j$ 的单点概率至多 $C_F/M$，由 (6) 和 Cauchy，
$$
 E_{k_j}\!\sum_{|i-k_j|\le d}\|\Delta g_*\|_2
       \le C_F (d+1)M^{-1/2}.
$$
只须对 $O(M)$ 个可能接近 $k_j$ 的缝相加。总费用至多
$$
          C_F R\sqrt h\,(d+1)\left(M^{-1/2}+((d+1)/M)^{1-\Delta}\right)
                                             =O_F(N^{1-\delta})
$$
取小的 $\delta>0$，因为 $0.9(1-\Delta)-0.1>(1-\Delta)/2$。对有限个 $j$ 相加即可，第二行按反向同理。

## 尚缺的有号和

两行平均后每条缝读
$$
       \tfrac12 E\big[J_i\{f_i g_{i+1}-f_{i+1}g_i
                                       -(\Delta f)(\Delta g)\}\big]
                                              +O(N^{-\infty}).      \tag{8}
$$
从 (5) 得 $E[T_i f_i\Delta g], E[T_{i+1}(\Delta f)g_{i+1}]$ 都是任意快降，余式由展开得到。第二项已含两个条件增量，第一项仍是交错的一次差。它不等于 $\Delta(fg)$，而 (6) 也只给出两个增量的平方和有界。要用此法证明共形，还需对 (8) 的有号总和取得 $o(N)$。保留外框时，关于单条缝的中面反射通常会改变外框的位置。
