# 宽度远大于场长度时互补荷源的表面项

研究推导，待复核。三维最近邻铁磁单位球面，固定任意有限 $N\ge2$，二次幂边长 $L$ 的周期立方盒，$A=L^2,\ V=L^3$。沿用[半盒互补源](liouville.md)的 $\zeta=X+\mathrm i Y$ 和两半符号。记
$$
       D(p,q)=\log\left\langle
           \exp\sum_i(p_i\zeta_i+q_i\bar\zeta_i)\right\rangle_0,\qquad
       D_L(h)=D(h\mathbf1_+,h\mathbf1_-).
$$
取 $h\downarrow0,\ R=h^{-1/2},\ L/R\to\infty$，允许任意相对速度。令 $m=m_*(\beta)$，$\rho$ 为体刚度，在 $m=0$ 时 $\rho=0$。

## 结论

对任一 $\beta_L\to\beta>0$，沿上述极限有
$$
              \boxed{\qquad
              \frac{R}{A} D_L(h)\longrightarrow 8\sqrt{2\rho m}.
                     \qquad}                                       \tag{1}
$$
因此固定 $\beta$ 时收敛在正紧温区一致。这里有两条接缝，每条的贡献为 $4\sqrt{2\rho m}$。两半分别只有一种荷，内部无单独的增压。只取有序点时，(1) 的常数与[同阶场长度的精确式 (2)](liouville.md#结论)在大自变量处一致。本页不交换两次极限。

## 任意逐层源的上界

写 $p_n,q_n\ge0$ 表示第 $n$ 层上恒定的源。对任意周期实表 $\alpha_n$，令
$$
      H_n=p_n e^{-\alpha_n}+q_n e^{\alpha_n},\qquad
      v_n=\alpha_{n+1}-\alpha_n.
$$
若 $\max_n(H_n+|v_n|)\to0$，则
$$
       \boxed{\quad
       D(p,q)\le A\sum_n
           [(m+o(1))H_n+(\rho/2+o(1))v_n^2] .
       \quad}                                                       \tag{2}
$$
无与源无关的面积或体积误差。

在同一周期盒上记 $\mathcal P_L(v,H)$ 为每点联合增压，每条时间键施以化学势 $v$，每点加实场 $H X$。则沿 $H\downarrow0,v\to0$，
$$
             \mathcal P_L(v,H)
                   \le (m+o(1))H+(\rho/2+o(1))v^2.                  \tag{3}
$$
无偏移项用固定小正场割线再撤场。对其余项，固定正场或零场的
$[\mathcal P_L(v,H)-\mathcal P_L(0,H)]/v^2$ 在 $|v|$ 每次加倍时不减，见[条件圆周的二次比较](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)。正场只须多接一枚公共场点。将 $|v|$ 倍增到 $[s,2s]$，$s>0$ 固定。此时 $\mathcal P_L(v,H)\le\mathcal P_L(v,0)+H$ 由[带场转移范数](scale.md#化学势上界保留有限盒)，无场项趋向体化学势增压 $g_\beta(v)$。最后 $s\downarrow0$ 用[体二次系数及变温极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)即得 (3)。这说明 (3) 的小量对 (2) 所用全部层可一致取。

逐层按荷守恒将两源改成 $p_n e^{-\alpha_n},q_n e^{\alpha_n}$，时间边多出化学势 $\pm v_n$。令 $T_v$ 是只加该偏移的时间转移，层内边在两端各取一半，$T_v$ 为正自伴，因每个整数荷扇区只多正常数。新源在该层的实部给乘子 $E_{H_n}^2$，$E_H=\exp(H\sum_{\rm 层}X_i/2)$，其余相位是酉乘子。对乘积迹作 $L$ 个指数均为 $L$ 的 Schatten 不等式，在每个因子内又有
$$
  \|E_{H_n} T_{v_n} E_{H_{n+1}}\|_L
    \le\|E_{H_n} T_{v_n} E_{H_n}\|_L^{1/2}
           \|E_{H_{n+1}} T_{v_n} E_{H_{n+1}}\|_L^{1/2} ,
$$
在中间拆开 $T_{v_n}^{1/2}$ 即可。酉乘子可放在因子最外侧。右侧各范数的 $L$ 次方正是同一周期上的齐次配分，偏移反号不影响它。除去真空配分并用 (3) 就得到 (2)。

## 最优的两侧表

令 $z_n$ 为该层到最近接缝中面的格点距离，半整数取值。取固定 $l>0$，
$$
                   \alpha_n=2\sigma_n\log(1+l z_n/R).
$$
一共四段从接缝向半盒内部延伸的区间。每段 $\sum H_n$ 乘 $R$ 趋于 $\int_0^\infty(1+l x)^{-2}dx=1/l$，每段 $\sum v_n^2$ 乘 $R$ 趋于 $4l$，接缝及转折层只多 $O(R^{-1})$ 的归一化误差。故 (2) 给
$$
                  \limsup \frac R A D_L(h)
                            \le 4(m/l+2\rho l).
$$
在有序时取 $l=\sqrt{m/(2\rho)}$ 即得所需上界。若 $m=0$，取 $l=1$ 给上界零，无源展开给 $D_L(h)\ge0$。余下只须在有序紧区间工作。

## 在两缝附近补入齐次背景

取固定 $M>1$。在离每条缝 $2MR$ 以内取相反两侧的实非负光滑源 $p,q$，分别不超过 $h\mathbf1_+,h\mathbf1_-$。关于每条缝按格距 $R$ 缩放后，用同一对紧支函数 $f_+,f_-$ 乘 $h$，以进入 $+$ 半盒的方向为正，$f_+$ 支于 $[0,2M]$，$f_-(s)=f_+(-s)$。取 $0<b\le1$，置 $w_i=bh$ 在全盒恒定。则
$$
  \boxed{\quad
      D(p+w,q+w)-D(w,w)
            \le D_L(h)+ C_M b^{1/4} A/R .
       \quad}                                                       \tag{4}
$$
先由[同号次可加 (6)](liouville.md#沿横场方向延拓)分别拆两类源。右侧只须控制额外的 $D(p,w)$ 与 $D(w,q)$，再用非负系数使 $D(p,q)\le D_L(h)$。对第一项，在 (2) 选
$$
    \alpha_n=\tfrac12\log(1/b)
               -2\log(1+b^{1/4}\operatorname{dist}(n,S)/R),
$$
$S$ 为两条缝周围半宽 $2MR$ 的层并。$p_n e^{-\alpha_n}$ 只在 $S$ 上用，至多 $\sqrt b/R^2$，另一项至多
$\sqrt b\,R^{-2}(1+b^{1/4}\operatorname{dist}(n,S)/R)^{-2}$。
差分的平方同阶，三者之和对层求和至多 $C_M b^{1/4}/R$。第二项反号处理即得 (4)。这是先在任意固定 $b$ 上令 $R,L/R$ 趋无穷的估计。

## 齐次背景中的紧支扰动

对固定 $b>0$ 和上述两个轮廓，设
$$
    B_L(t)=\frac R A[D(w+t p,w+t q)-D(w,w)] .
$$
则
$$
 \boxed{\quad
 \lim B_L(1)=2\min_{u\in H^1(\mathbb R)}
   \int_{\mathbb R}
     \left[\frac\rho2|u'|^2+2mb(\cosh u-1)
                    +m(f_+ e^{-u}+f_-e^u)\right] ds .
       \quad}                                                       \tag{5}
$$
系数二来自两条缝。先保留对 $t$ 的依赖。由[两源锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$B_L(t)$ 在 $\operatorname{Re}t>-b$ 取由零开始的全纯对数。在复紧集上，用源展开取模后把 $t$ 改成 $|t|$，再用 (4) 的证明及 $D_L(C h)$ 的上界，得实部一致有界。故它们成正规族。

说明 $t=0$ 处的 Taylor 系数。基点为齐次实场 $h_0=2b h$，用[单个周期盒的系数](liouville.md#有限周期的场波系数) $C_j$，$h$ 的位置改用 $h_0$。对于任意固定 $j$、合计动量零及 $|k_i|\le B/R$ 的格频，$C_j$ 一致趋向[驻值系数](../thermal/texture.md#变分式的系数)在相应 $k_i/\sqrt{h_0}$ 上的值，$B<\infty$ 任意。给出两种相对速度下的依据。

* 若 $h_0\le L^{-2+\theta}$，以[单盒传递式 (4)](liouville.md#有限周期的场波系数)从 $L^{-2+\theta}$ 积到 $h_0$。对数区间至多 $\theta\log L$，且固定阶合并后的格频始终为 $O_j(L^{-1+\theta/2})$，在[有限尺寸的允许范围](../thermal/passage.md#统一标量估计)内。缩放动量有界，故同一 Grönwall 估计成立。$\theta$ 可按 $j$ 取小。
* 若 $h_0>L^{-2+\theta}$，直接用[体量系数 (2)](../thermal/texture.md#结论)与[有限周期比较](../thermal/motion.md#体量与插值规则)。这里即使 $L$ 比 $R$ 的任意幂都大，比较也适用。因为只比较固定数目的单点场腿，距离 $D$ 的求和代价是 $D,R$ 的固定多项式，在 $D\ge R^{1+\eta}$ 处由[位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)给出的 $\exp[-c\log^2(2+D/R)]$ 吸收，取 $\eta>0$ 充分小。近处作周期加倍时相应的误差是 $L,R$ 的固定多项式乘 $\exp[-c\log^2(2+L/R)]$，由 $L/R\gtrsim_b L^{\theta/2}$ 可求和。没有将总层数乘到截断尾的每一项上。

所有格频还都有 $|C_j|\le C_j'$，因为可在复场波参数的固定小圆盘内用 $C V h_0$ 控对数，再作 Cauchy 微分。现在以 $R$ 为空间单位。单条缝的任一紧支轮廓 $f((n-n_0)/R)$ 在 $k\in(2\pi/L)\mathbb Z$ 的第一轴 Fourier 系数，以 $L^{-1}$ 归一，在 $kR$ 的紧集上为
$$
       \frac R L e^{-\mathrm i k n_0}
                 \left[\int f(s)e^{-\mathrm i k R s}\,ds+o(1)\right],
$$
在整个格频段上模长至多 $C_j (R/L)(1+|k|R)^{-j}$，由紧支光滑差分即可。另一条缝的轮廓先作反射再平移 $L/2$。展开 $B_L^{(j)}(0)$，乘在 $C_j$ 前的体积因子是
$$
              (R/A)V h^j h_0^{1-j}=(L/R)(2b)^{1-j}.
$$
只有 $j-1$ 个独立动量，故前式和 $j$ 份 $R/L$ 恰给 Riemann 和，尾部由任意阶衰减控制。若两缝都出现，在独立动量中至少有一个 $k$ 的格频指标 $L k/(2\pi)$ 带交错符号，分奇偶两次 Riemann 求和相消。单缝的极限则是用连续频率的驻值系数积分，两缝由反射给相同的量。

更具体地，在 $s$ 坐标上用
$$
        H_t(s)=2b e_X+
          t[(f_++f_-)e_X+\mathrm i(f_+-f_-)e_Y]
$$
作驻值公式的场表，取趋向 $e_X$ 的分支。所得系数与上面的极限一致。在线性化方程上就是用 $(2mb-\rho\partial_s^2)^{-1}$，其余各阶只作乘积、微分和同一逆算子，Fourier 变换后与[周期驻值](../thermal/texture.md#变分式的系数)逐阶同式。缩放由 $k/\sqrt{h_0}=kR/\sqrt{2b}$ 给出，$j$ 枚腿中的每一枚按 $1/(2b)$ 加入，再乘场常数 $2b$，正合 $(2b)^{1-j}$。在实线上也可在 $H^2$ 内对切向变量用隐函数定理，减去基点常数后各项可积，源紧支且逆算子核指数衰减。

取 $n=(\cosh u,\mathrm i\sinh u,0,\ldots,0)$，即得 (5) 右侧两枚 $f$ 前各乘 $t$ 的泛函。$t\ge0$ 时其二阶变分至少为 $\int[\rho|\delta u'|^2+2mb|\delta u|^2]$，故唯一极小，且在整条非负半轴实解析。这里一维 $H^1$ 嵌入有界连续函数，势的导数是 $H^1$ 到其对偶的解析函数。由正规族唯一性，$B_L(1)$ 的极限就是 (5)。

## 去掉背景

将 (4)、(5) 合用，先送 $b\downarrow0$。下界中可直接丢掉非负的 $2mb(\cosh u-1)$ 并只保留 $[-M,M]$。极小点因对称性满足 $u(-s)=-u(s)$，故 $u(0)=0$。取 $f_+$ 在 $[\delta,M]$ 恒一，令 $\delta\downarrow0$，得到
$$
  \liminf \frac R A D_L(h)
       \ge4\inf_{u(0)=0}\int_0^M
                        [\rho |u'|^2/2 + m e^{-u}]\,ds .
$$
边界小段的损失一致可控，因为能量有界时从零点积分给 $|u(s)|\le C\sqrt s$。若能量无界则无须保留下界。最后令 $M\to\infty$。对有界能量列，区间内必有 $s_*$ 使 $u(s_*)\to+\infty$。在 $[0,s_*]$ 上用
$$
         \rho|u'|^2/2+m e^{-u}\ge
                         \sqrt{2\rho m}\,|u'| e^{-u/2}
$$
得到下极限至少 $2\sqrt{2\rho m}$。四份合计即得 (1)。这一步把背景的体积项通过相减精确消去，再取趋零背景，未用普通边界误差直接比较两个盒子。
