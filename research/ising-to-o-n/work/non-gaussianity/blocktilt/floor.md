# 宽纪录间共同的微观荷系数

**研究推导，待复核。** 三维最近邻球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的零场周期热力学极限 $\pi$，假设 W。用[内侧选窗](inside.md#结论)的 $G,g_R,b_R,d_R$。一列称宽纪录是指 $b_l\le C(R/l)^\rho b_R$ 对 $1\le l\le R$ 成立，常数固定，$3/2<\rho<2$。

## 结论

沿全部宽纪录有同一个极限 $d_R\to d\ge0$，极限不依赖纪录常数与指数。若 $d>0$，则有一列常数
$$
         \boxed{\qquad
         0<c_j\le1,\qquad c_0=c_1=1,\quad c_2=d/\sqrt2 .
               \qquad}                                               \tag{1}
$$
对每个固定 $j\ge1$、固定有限列宽纪录尺度 $R_a\to\infty$，在每个尺度取格点窗
$$
    h_a\ge0,\quad G(0,h_a)=1,\quad
    \operatorname{supp}h_a\subset\{c R_a\le|i|\le C R_a\},
              \qquad \|h_a\|_\infty\le C/(R_a^3 g_{R_a}).
$$
则对任意固定实数 $t_a$ 有
$$
        \boxed{\quad
         \frac1{j!}\pi\!\left[z_0^j
                        \left(\sum_a t_a\bar z_{h_a}\right)^j\right]
                  \longrightarrow c_j\left(\sum_a t_a\right)^j .
           \quad}                                                   \tag{2}
$$
特别，任意宽纪录上的[微观荷投影](degree.md#结论)满足 $a_j=c_j/d^{j-1}>0$。还可在轴向真格点取
$$
           \boxed{\qquad
          \pi[z_0^j\bar z_{R e_1}^j]\asymp_j g_R^j
                         \quad(R\text{ 为宽纪录}).
               \qquad}                                               \tag{3}
$$
结论只涉及分离响应。不能把 (2) 或 (3) 当作 $z_i^j$ 本身在磁单位下的格点二阶有界性。

## 先有正底

$d_R$ 有统一上界，由普通四腿上界。若两列宽纪录有不同的极限，以较小者作内端，较大者取任意足够远的子列作外端，两个端点可合用较大的指数和常数。于是与[无向外假设的比较 (1)](inside.md#结论)矛盾。故共同极限存在。

设 $d>0$。对每个固定 $j$，在[轴盒](carrier.md#结论)的记号下有
$$
                            \liminf m_j(R)>0                         \tag{4}
$$
于每列二进宽纪录。确实每个 $m_j(R)>0$，由有限路径保留的正性和紧性。若有趋零列，就能沿其选出两端 $r\ll s$ 使 $m_j(s)/m_j(r)\to0$。此时 $d_s/d_r\to1$，仍与所引比较矛盾。

## 从单腿和双腿定出多项式

对任意实格点窗 $h$ 定义
$$
            B_j(h)=\pi[z_0^j\bar z_h^j]/j!,\qquad B_0=1 .
$$
同名记号也表极化。给定有限多份 $h_a$，$B_j(\sum_a t_a h_a)$ 的各系数有界，因为对非负 $h$ 有 $0\le B_j(h)\le G(0,h)^j$，见[单侧荷源 (2)](../../phase-diagram/charge.md)。以下只需
$$
        B_1(h_a)=1,\qquad B_2(h_a,h_b)\to d/\sqrt2
                                     \quad\text{对一切 }a,b .        \tag{5}
$$

先看两个尺度可比的情形。两窗各自把格点权乘上共同尺度 $R$ 的 $g_R$ 后是高度 $O(R^{-3})$ 的非负窗，支在按该尺度分开原点的有界壳上。用[分离 Wick (1)](../frame/rigid.md#分离词)，对互离的两枚位置 $i,k$，
$$
              \tfrac12\pi[z_0^2\bar z_i\bar z_k]
                     =\big(d/\sqrt2+o(1)\big)G(0,i)G(0,k).
$$
两位置彼此过近时用普通四腿界，按实际窗积分后一致可略，故有 (5)。

若 $r=R_a\ll s=R_b$，记 $h=h_a,\ H=h_b$，先把根从 $0$ 移到 $|i|\le\epsilon r$，$\epsilon$ 小于内窗间隙的一半。按[一根弱腿的平均系数 (1)](single.md#结论)，
$$
  \frac1{r^3}\sum_{|i|\le\epsilon r}
   \left|\frac1{2\alpha d_r}\pi[z_i^2\bar z_h\bar z_H]
                                    -G(i,h)\right|\longrightarrow0 ,
                 \qquad \alpha=1/\sqrt2 .
$$
用到的远点权为 $G(0,a) H_a$，普通远行在内端一致趋一。内窗乘 $g_r$ 后总质量上下有界，允许用[一根弱腿换窗](derivative.md#结论)。为恢复根本身，先在内窗取固定光滑密度的格胞权再作根势归一。此时将 $i$ 平移回零，内窗在 $g_r$ 单位、外窗在 $g_s$ 单位的总变差均趋于小量，只要外窗也按固定光滑密度选取。具体两者分别为 $O(\epsilon),O(\epsilon r/s)$，格胞积分的平移界直接给出。普通四腿界控制替换误差，送 $\epsilon\downarrow0$ 即得 (5) 的光滑版。

给出向任意窗的扩展，避免依赖变动窗的平移连续性。对 $B_2$，有
$$
             D(h,k)=G(0,h)G(0,k)-B_2(h,k)\succeq0
$$
由[一访矩阵](../traceaxis/active.md#一访的矩阵)。若 $h,h'$ 在同尺度均满足本文条件，由已证可比情形，$D(h-h',h-h')=o(1)$。与任一其它尺度的窗在 $D$ 下作 Cauchy，因 $D(k,k)\le1$ 即可换窗。于是得任意两尺度下的 (5)，不可比但未预设倍率极限时取子列即可。

现在将全部 $B_j$ 的有限元多项式沿进一步子列取系数极限。对任一 $h=\sum t_a h_a$，关于 $u$ 的多项式
$$
                        \sum_{\ell=0}^j\binom j\ell
                                     u^{j-\ell}B_\ell(h)
$$
每次及极限均只有实根。确实用[实锥](boost.md#实锥)将 $(u-\mathrm i z_0)^j$ 与 $\exp(\mathrm i\bar z_h)$ 同用，实 $t_a$ 以实特化代入，按总荷取指数中的对应次数。首项恒为一。若 $\sum t_a=1$，由 (5) 极限各根的平方和恰为 $j^2-j(j-1)d/\sqrt2$。故 $B_j$ 的极限在这张实仿射面上一致有界，只能是常数。齐次性给 (2) 的形式，暂时允许常数依赖子列。

把任两列的各一份窗拼入同一张表，以上结论排除了同一 $j$ 有不同的系数聚点。于是 $c_j$ 与尺度、窗口和子列无关。取轴盒内达到极小值的窗，由 (4) 有 $c_j>0$，上界由单侧荷源给出。这也证明 (2) 的逐槽极化。

## 两个真点

取一份轴盒正窗 $h$，支在第一坐标约为 $2R$ 的小盒，按 $G(0,h)=1$ 归一。用第一坐标为 $R/2$ 的反射 $\vartheta$ 及 (2)，
$$
   (j!c_j+o(1))^2
       \le\pi[z_0^j\bar z_{R e_1}^j]\,
                          \pi[z_h^j\bar z_{\vartheta h}^j]
       \lesssim_j\pi[z_0^j\bar z_{R e_1}^j]\,g_R^{-j}.
$$
末步只用跨面普通二点及同号上界。半整数面也可用，见[末端反射](../duplicate/layer.md#迭代与反射)。另一方向直接由同号上界，得 (3)。

对 $N=3,4$，[高偶荷线性投影](../duplicate/harmonic.md#两处限制)的上界用未反射的格点二阶范数。特别 $j=4$ 时，若用非负体窗在 $R$ 盒上平均，(3) 中的 $g_R^4\lesssim R^{-4}$ 小于格点对角 $R^{-3}$ 的量级。要借助该上界排除 $d>0$，还须克服这份对角费用，或得到在两侧分离时用反射二阶范数的估计。
