# 在任意一份短距极限上检验原格单磁原子

**条件推导，待复核。** 三维最近邻自由 XY，临界标准柱曲率一致有界。写 $v_s^2=X_s/s^3$，$X_s$ 是临界点积在 $Q_s$ 的和。取整数 $s\to\infty$ 及 $0<b_s<\beta_\chi$，令 $m=m_{\rm ax}(b_s)$，只要求 $sm\to0$。$a=a(b_s)$ 是[原格零横动量层原子](../mass/patch.md#真实零横动量空间)，先在每一个格距送时间到无穷。

## 只需混合近似的一个有限精度

用 $1/s$ 作格距，$j^s=s^2 b_s\sin\nabla\theta$ 读键中点。$\Phi^s=c_s s_x/v_s$，其中 $s_x$ 是二维单位自旋，标量 $c_s$ 有界。假设同色磁二点在互离紧集上一致趋向 $|x-y|^{-2\Delta}$，$\Delta>0$。取[小接线严格幂 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的 $1/2<\gamma<1$，并取
$$
             d=1+2\gamma,\qquad A> 100/(d-2).
$$
使用[一流两磁模板 (2)](mixed.md#结论)的记号。需要一份固定光滑核，三槽在单位球内互离，按相同公式用 $\Phi^s,j^s$ 和上述极限真空值中心化。在半径 $s$ 的壳上要求
$$
       \limsup_s\mathcal N_s^{b_s}(j_i^s-L_{h,i}^s)
                                   \le C_A h^A,\qquad 0<h<1/100 .    \tag{1}
$$
$\mathcal N_s$ 用该中心的四倍自由盒作预测一阶范数。则
$$
                   \boxed{\qquad
                    \liminf_s\frac{a(b_s)}{s^2v_s^2}>0 .
                          \qquad}                                   \tag{2}
$$

(1) 可由一次共形极限的[有限能带制备 (4)](mixed.md#为何只有一流两磁就够)取得，只要实际温度下互离的至多两流四磁核在 $s$ 单位收敛到那份几何核。这里只需该页的临界反射范数推导。具体地，从 $r=\lceil 3hs\rceil$ 起用[单镜传整壳 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)，取幂 $A+2$。在起始半径单流预测付 $C h^{-2}$。对乘积逐槽在小比例的 $hs$ 上预测，流仍付 $C h^{-2}$，每枚磁腿的 $h^\Delta$ 用同列临界磁标度抵消。若不加临界标度而只给实际的互离核收敛，则用 $v_{\lfloor c hs\rfloor}/v_s\le C h^{-3/2}$ 粗付 $C h^{-5}$，把传递幂增至 $A+5$。在 $2r\le l\le s$ 中，各个反射范数用那个极限的 (4)，取达到加权最大项的子列即可。移动温度时传递常数的统一见[升温板 (2)](../thermal/warmplate.md#反射误差传到所有固定壳)。本页不需要对实际热态在宏观固定长度成立的高能谱估计。

## 以真实命中量归一

把 $D=Q_s$ 硬接为自由角 $\alpha$，记此图为 $*$，$z_i=e^{\mathrm i\theta_i}$。用
$$
 \begin{aligned}
     M_D(y)&=E_*[e^{\mathrm i\alpha}\bar z_y],&
           U_n&=\sum_{y\in\mathbb Z^2} M_D(n,y),\\
     \ell(F)&=E_* F,&
     B_n(F)&=U_n^{-1}\sum_{y\in\mathbb Z^2}
                         E_*[e^{\mathrm i\alpha}\bar z_{(n,y)} F].
 \end{aligned}
$$
$B_n(1)=1$。在每个固定格距，
$$
              c s\sqrt a\le\lim_{n\to\infty} e^{mn} U_n<\infty .    \tag{3}
$$
下界由[平面命中 (4)](../mass/fixed.md#平面命中和全对齐)和把片扩大到 $D$。极限的存在也可从该页 (5) 直接看出。$U_n$ 用有界的局部钉扎密度乘一枚远端自旋表示，内块换成 $Q_s$ 不改变证明。横向和定义的第一向量在时间 $5s$ 的反射面上范数有限，对第二向量为单磁平移和的任意线性组合，(5) 给出有界线性泛函。此处允许常数依赖格距和 $m$。第二向量乘 $e^{mn}$ 后强收敛到谱顶投影乘固定标量。也可用[真实零动量空间](../mass/patch.md#真实零横动量空间)。

取固定大整数 $L$。让读数 $F$ 支在一枚半径 $s/2$ 的小盒，中心 $x$ 满足 $\big||x|_\infty-Ls\big|\le 3s$。有
$$
   |\ell(F)|\le C\mathcal N_s(F),\qquad
   \limsup_n |B_n(F)|\le C L^2 e^{4mLs}\mathcal N_s(F).              \tag{4}
$$
先在 $x$ 的半径 $s$ 壳作预测。再给出 $C_L=\partial Q_{3Ls}$ 全部外壳角，远端自旋的条件均值模至多为全正磁化 $M_{C_L}(n,y)$，由[任意角与全正](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)。外壳内有硬角，给出外壳后不影响外部。绝对值留给内角 $e^{\mathrm i\alpha}$ 和刚才的预测，后者在 $*$ 图的一阶范数由[分盒切口](../thermal/pair.md#用自由盒一阶范数预测多个标签)上盖至 $C\mathcal N_s(F)$。切口时把锁角的全部端点列入外端，曲率只读未改动的环带。这里的额外因子为
$$
                   U_n^{-1}\sum_y M_{C_L}(n,y).
$$
用 $O(L^2)$ 个 $D$ 的平移覆盖 $C_L$，时间平移量 $t$ 至多 $4Ls$。由[平行场次可加](../../../ising-to-o-n/work/lee/response.md#正场与分离源)的硬极限，每份只付 $U_{n-t}/U_n\to e^{mt}$。得 (4)，也给足够大 $n$ 时横向和的绝对收敛。不需在横向求和中付 $m^{-2}$。

在以上小盒内的任意磁点 $i$ 满足
$$
                    M_D(i)\le C v_s L^{-d/2}.                       \tag{5}
$$
给出以原点为中心、半径 $\lfloor Ls/3\rfloor$ 的整壳，分开 $D$ 和 $i$。两个条件预测的模均可取全正上盖。内端的全正磁化是两组接线点积，由[接线与曲率比较](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)及小接线严格幂付 $C L^{-\gamma}$。外端有半径 $cLs$ 的空闲盒，由[一臂上盖](../insertion/energy.md#磁板的实场比较)和[滑动红外](../../../ising-to-o-n/work/infrared/scale.md)付 $C v_{\lfloor c Ls\rfloor}\le C v_s L^{-1/2}$。这正给 $d>2$。

## 实相位下保住严格幂

反设沿一列 $\sqrt a/(s v_s)\to0$。取同一小盒中的 $P=\Phi^s_i\cdot\Phi^s_{i'}$，取实流窗的响应 $T(z)$，归一化在格步 $hs$，与两磁点分离至少 $c hs$，两磁点之间亦然。对
$$
        D_n(z)=B_n(P T(z))\,\ell(T(z))-B_n(T(z))\,\ell(P T(z))
$$
有
$$
 \begin{aligned}
       \limsup_s\limsup_n\sup_{z\in\mathbb R}|D_n(z)|
                                             &\le C L^{-d},\\
       \limsup_s\limsup_n\sup_{|z|\le2}|D_n(z)|
                                             &\le C L^2 h^{-6}.
 \end{aligned}                                                       \tag{6}
$$
第一行用[共同相位下的交换](residue-flow.md#在同一相位下交换)。其逐格距上界为
$$
     C v_s^{-2} M_D(i)
          \left(\frac{a e^{mi'_1}}{\lim_n e^{mn}U_n}
                                      +M_D(i')\right)
                   +(i\leftrightarrow i').
$$
确实，取实相位交换后让两条交叉路径各自求和，对接线图的二点用未接线自由二点加两磁化乘积。用 (3)、(5) 和 $sm\to0$，在每个固定 $L$ 得第一行。第二行由 (4) 和[条件响应 (4)](../shell/gram.md#各阶接触项)。可先把流窗分成固定多个有正余量的小窗，对每个小窗分别作一次微分。两磁点的壳预测粗用 $v_{\lfloor c hs\rfloor}/v_s\lesssim h^{-3/2}$。所用横向和对 $z$ 局部正常收敛，(4) 的证明在紧集上一致。

取固定 $N$ 大到 $d'=d-(d+2)/N>2+(d-2)/2$。用 $N$ 点实差商，步长为小常数乘 $(L^{-d-2} h^6)^{1/N}$，用复盘控余项，得
$$
          \limsup_s\limsup_n |D'_n(0)|\le C L^{-d'}h^{-6/N}.         \tag{7}
$$
由于 $\ell(T'(0))=\ell(P T'(0))=0$，该导数即 $B_n((P-\ell(P))T'(0))$。把这份上界用于 (1) 的模板，按 $du\,dv\,dw$ 的积分单位只再付 $h^{-2}$，即由 $hs$ 单位的流窗改回 $s$ 单位下的流点平均。额外的 $h^{2\Delta}$ 可以舍去。核对流槽的光滑上界在另两槽位置上统一。

## 再用一次点式

记 $F_j$ 为下列量，$j=0,1,2$，
$$
       F_j=\limsup_s\limsup_n\
          \sup_{\big||x|_\infty-Ls\big|\le (j+1/4)s}
                                      |B_n(j^s(x))|.
$$
上确界含全部方向。由 (4) 及[单键壳预测](../mass/sharp.md#单端在临界时的整壳预测)，$F_2\le C L^2$。对 $j=0,1$，
$$
             F_j\le C_A \left(
                  L^2 h^A+L^{-d'}h^{-8}+ L^{-d} F_{j+1}\right).    \tag{8}
$$
第一项是 (4) 传递 (1)，第二项是 (7)。末项是换回模板的真空常量。事实上对 $P$ 用
$$
         G_b(i-i')\le G_*(i,i')\le
                                  G_b(i-i')+M_D(i)M_D(i')
$$
以及 (5)，则 $\ell(P)$ 相对实际真空的差至多 $C L^{-d}$。固定 $h$ 先取格距极限后实际真空就是模板使用的二点。此处保留旁边那一枚流的 $B_n$，用 $F_{j+1}$，不在第一步便换成粗界。一切估计可对移动的格点取上确界，因几何常数相同，固定 $h$ 时互离磁核一致收敛，模板核计入体元后总变差有界。

取 $h=L^{-(d-2)/24}$。因 $A(d-2)/24>4$，$d'-(d-2)/3>2$，前两项均为 $o(L^{-2})$。最后一项迭代两次只余 $C_A L^{2-2d}=o(L^{-2})$。于是 $F_0=o(L^{-2})$。另一方面，对 $Q_{Ls}$ 连同 $\alpha$ 同时旋转，单位荷 Ward 给
$$
           1=|B_n(1)|\le s^{-2}\sum_{e\ {\rm 出边}} |B_n(j^s_e)|.
$$
先送 $n$，再送格距，得 $1\le C L^2 F_0$，矛盾。证得 (2)。全程只需 $L$ 在格距极限之后任意大。
