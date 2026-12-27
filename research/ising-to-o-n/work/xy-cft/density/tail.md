# 给定紧处真角后整面远尾的一份估计

**原格推导，待复核。** 三维最近邻临界自由 XY，无需 W。取 $\Gamma=\{z=0\}$，$\Gamma_L=\Gamma\cap Q_{\lfloor Ln\rfloor}$。$q$ 为全格律在 $Q_{\lfloor C_0 n\rfloor}$ 内任意删弱后的真实律，$C_0\ge1$ 固定。本页前两节不要求反射对称。给定真角的条件律一律在 $q$ 中计算。

## 结论

取 $B$ 为 $Q_{\lfloor C_0 n\rfloor}$ 内任意真角表。设 $L\ge L_0(C_0)$，$\mathcal Z$ 为预先给定的真角，位置是固定有限个轴向格长方体的并，可含整面或其部分。对某个固定 $\eta>0$ 有
$$
 \boxed{\qquad
    \limsup_{n\to\infty}
       I_q(B:Q_{\lfloor Ln\rfloor}^{\,c}\mid\mathcal Z)
                                 \le C L^{-\eta} .
                      \qquad}                                    \tag{1}
$$
位置名在信息量中代表相应的真角。有重叠的读数只保留在条件部分。特别令
$$
          T_L(\Gamma)=
          \|q(B\in\cdot\mid\Gamma)-q(B\in\cdot\mid\Gamma_L)\|_{\rm TV},
$$
变差对模至多一测试取上确界。取 $\mathcal Z=\Gamma_L$，由数据处理与 Pinsker，
$$
                  \limsup_n E_q T_L^2 \le C L^{-\eta}.             \tag{2}
$$
可将 $\Gamma_L$ 换成整张 $\Gamma$ 在某一切向坐标不大于 $Ln$ 的半面，仍只须新旧读数的差在 $Q_{\lfloor Ln\rfloor}^c$。更一般的长方体也可用。

## 在两道完整环上各给一份报告

取格尺度 $r=\lceil 8 C_0n\rceil$，$R=\lfloor Ln/8\rfloor$，使 $R\ge 8r$。记 $g_l$ 为全格普通轴值，$a_l^2=g_l$，$X_l$ 为全格 $Q_l$ 上的二点和。按[两阶增长 (1)](../aperture/kernel.md#两阶接线)可取 $1/2<\nu<3/4$ 使
$$
     X_l\asymp l^3 g_l,\qquad
        a_t/a_l\le C(l/t)^\nu,\qquad g_l/g_t\le Ct/l
                              \quad(1\le t\le l).
$$
对 $s=r,R$ 各取一套点精度至多 $C M/X_s$ 的独立逐点高斯报告 $D_s$，全部根在半径 $[3s/4,5s/4]$ 的完整环内。对任意固定 $k>0$，先取充分大的 $M$，再令 $n$ 充分大，能取到
$$
     I_q(Q_{\lfloor s/2\rfloor}:Q_{2s}^c\mid\mathcal Z,D_s)
                               \le C_k M^{-k}.                    \tag{3}
$$

这里只在环上用[分段分隔 (1)](../twoleg/ramp.md#结论)，不把删过的内盒当作完整原格。把 $\partial Q_s$ 分成有界个不交的矩形片 $U_j$，每片放在以片上一点为中心、半径 $l=\lfloor s/100\rfloor$ 的格盒内，八倍盒完整。各片在各自一倍和两倍盒间按所引 (1) 布置报告，变化参数彼此独立，单表精度不超过 $M/X_l$。所有报告的并记为 $D_s$。允许位置重叠，独立同点报告可合为一份，总精度由片数及固定比例下的比较控制。

给定各片参数，由中壁分隔及链式，
$$
    I_q(Q_{\lfloor s/2\rfloor}:Q_{2s}^c\mid\mathcal Z,D_s)
        \le\sum_j I_q(U_j:Q_{2s}^c\mid
                         \mathcal Z,U_1,\ldots,U_{j-1},D_s).
$$
给壁后各点报告仍只是各侧的独立私有处理。对第 $j$ 项固定其余各片参数，将其它报告作白底表，前面的矩形片归到真角预读表。当前片的参数仍有原导数下界，全部点的精度仍满足 $O(M/X_l)$ 的上限，两倍小盒外包含 $Q_{2s}^c$。故右端每一项对全体参数平均均为 $O_k(M^{-k})$。选一组实际值即得 (3)。

按[只在两端补读](../transmission/notch.md#只把辅助报告放在两端)或直接用链式，得到
$$
        I_q(B:Q_{\lfloor Ln\rfloor}^c\mid\mathcal Z)
              \le 2C_kM^{-k}+I_q(D_r:D_R\mid\mathcal Z).          \tag{4}
$$
确实先把 $D_r$ 加到内端，付第一份 (3)，再把 $D_R$ 加到外端，余项由第二份 (3) 控制，因为 $D_r$ 是第二个内端的私有处理。

## 两表之间

将两表精度分别乘 $t,u\in[0,1]$。对两表各取一根 $i,j$，记给定 $\mathcal Z$ 与两张当前报告后的条件协方差矩阵为 $C_{ij}$。由[双表微分 (5)](../twoleg/raw.md#给出两张不同位置的报告)，
$$
       I_q(D_r:D_R\mid\mathcal Z)=
          \frac12\int_0^1\int_0^1
              \sum_{i,j} v_i v_j E_q\|C_{ij}\|_{\rm HS}^2\,dt\,du ,
$$
$v_i,v_j$ 为各自原定精度。距离为 $R$ 的固定正倍。由[条件比较中的桥](../separated/aperture.md#条件比较中的桥)及 Ginibre，
$$
             E_q\|C_{ij}\|_{\rm HS}\le C g_R .
$$
这里只按普通桥总质量上盖，未用穿面位置的平移。对尺度 $s$ 内的报告根 $i$ 写
$$
       W_i=\max(1,s/(1\vee\operatorname{dist}(i,\mathcal Z))).
$$
距离指到给定位置的格距。对每个有限 $p$，按[局部匹配根矩](../twoleg/ramp.md#两个不含指数极限的局部界)得
$$
           \|\|C_{ij}\|_{\rm HS}\|_p
                     \le C_p M^C a_r a_R (W_i W_j)^\nu .
$$
具体地两根周围各取格半径 $\lfloor c s\min(M^{-2},W_i^{-1})\rfloor$ 的小盒，$s$ 用各自的尺度。盒留在完整环内，彼此正离。已读点协方差为零，半径不足一格的根用一。各小盒内精度乘本盒的 $X$ 有界，由 $X_l/X_s\lesssim(l/s)^{3-2\nu}$。给足两小盒外的全部角，余下两根各自的条件均值满足匹配矩界。再用条件 Jensen 和 Hölder，正如所引[双表证明 (6)](../twoleg/raw.md#给出两张不同位置的报告)。每个未读根到一张长方体的距离至多为 $t$ 的计数对 $1\le t\le s$ 是 $O(s^2t)$，故 $\sum_i W_i^v\lesssim s^3$ 对任何 $v<1$ 成立，求和限于未读根。

取 $\beta<1$ 充分接近一，使 $\nu(2-\beta)<1$。在二阶矩里提取 $\beta$ 次幂用一阶，其余用 $p=(2-\beta)/(1-\beta)$。求和并乘精度得
$$
         I_q(D_r:D_R\mid\mathcal Z)
                  \le C M^{C'}(a_R/a_r)^\beta
                  \le C' M^{C'}L^{-\beta/2}.
$$
令 $M=L^\xi$，取 $\xi>0$ 充分小，在 (4) 用固定 $k$ 即得 (1)。先在足够大的自由盒作以上各步，报告位置有限，真记录可截断。通过全格时与[分段分隔的穷竭](../twoleg/ramp.md#每道壳按剩余的信息计费)相同，也可先对有限端点分箱取下极限，再用条件鞅和有限分箱的上确界。若需固定实际报告参数，可保留第一步的参数平均至全格后再选择。

## 单侧附加权与有号条件

现在 $q$ 关于 $\Gamma$ 反射对称，反射记作 $\rho$。只在 $z>0$ 的半侧另乘非负权 $h$，要求 $q(h\,\rho h)\le C$。例如在 $z\ge c n$、离 $I$ 有固定余量的一个紧盒中删弱时取相应归一密度。又如[局部一阶测试 (2)](reset.md#局部一阶测试)的几何。给定 $\Gamma$ 后两侧条件独立且同律，故
$$
               E_q[h T_L]\le q(h\,\rho h)^{1/2}\|T_L\|_2.         \tag{5}
$$

取 $A,B$ 为紧盒中正、负侧真表，允许将镜面上的给定角列入 $A$ 以及足够大的 $\Gamma_L$。给 $0\le f(A,B)\le1$，定义
$$
 \begin{aligned}
     H(A,\Gamma)&=\int f(A,b)\,q(db\mid\Gamma),\\
     K_L(A,\Gamma_L)&=\int f(A,b)\,q(db\mid\Gamma_L),\\
     H_L(A,\Gamma_L)&=E_q[f\mid A,\Gamma_L].
 \end{aligned}
$$
则 $q(h f)=q(h H)$，且
$$
      |H-K_L|\le T_L,\qquad
      |H-H_L|\le T_L+E_q[T_L\mid A,\Gamma_L].
                                                                    \tag{6}
$$
最后一式因为 $H_L=E_q[H\mid A,\Gamma_L]$。$H_L$ 保持原来的 $q(f)$，故在[单边镜面的比较](../pulserow/detour.md)中可在固定 $L$ 使用。$K_L$ 只保到 $O(\|T_L\|_2)$，即使 $q(f)\to0$ 也不能以固定 $L$ 直接用零极限的推论。对 $h$ 乘过的第二项，(5) 没有给出
$$
       \lim_{L\to\infty}\limsup_n
                 E_q[h\, E_q(T_L\mid A,\Gamma_L)]=0 .
$$
因为再给了 $A$ 后，条件平均可读正侧真角。只将 $h$ 限在固定上界时可由 (2) 直接得到。
