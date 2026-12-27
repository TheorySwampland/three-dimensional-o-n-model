# 原表环的正场混合压强与两阶接线

研究推导，待复核。沿用[两任意弱端的真损失](reef.md)的记号与假设。用 $l$ 表整数尺度，$a_l=\sqrt{g_l}$，$h_l=(l^3a_l)^{-1}$。真实半径表按零场取，给定后只在角图加场。场 $v_i$ 的指数项为 $v_i\Re P_i$，$P_i=r_i e^{\mathrm i\theta_i}$。硬钉只固定角，不改变表。

## 结论

取外部最大尺度 $n$，任意固定 $C,J,\sigma>0$。除去 $O(n^{-J})$ 的表概率，在 $Q_{n^C}$ 内全部平移及 $n^\sigma\le s<R\le n^C$ 同时有以下结论。

1. 在[自由环](../../../ising-to-o-n/work/xy-cft/winding/replace.md) $L_s=Q_{8s}\setminus Q_{\lfloor s/8\rfloor}$ 中，以 $F_s(w)$ 表加场 $w$ 后内端 $I_s=L_s\cap Q_s$ 与外端 $\partial Q_{8s}$ 的全正角联合密度除以边缘密度积的对数。给任意固定 $\epsilon>0$，有仅依赖 $\epsilon$ 及上述固定参数的 $T$，使
$$
       \boxed{\qquad
           F_s(w)\le\epsilon,\qquad
           0\le w\le T h_s,\quad \operatorname{supp} w
                              \subset Q_{6s}\setminus Q_{2s}
             \quad\text{对某个 }w .
             \qquad}                                               \tag{1}
$$
2. 在完整角图上把 $Q_s,\partial Q_R$ 各自锁成一个自由角，记相对角的第 $k$ 谐波为 $\tau_k(s,R)$。则
$$
     \boxed{\qquad
       \tau_1(s,R)\asymp a_R/a_s,\qquad
       \tau_2(s,R)\asymp b_R/b_s .
           \qquad}                                                 \tag{2}
$$
两项上盖也适用于任意删弱图。一荷上盖及小接线也见[直接单根递推](../flat/ordinary.md)。

3. 写 $u_1(R)=a_R,\ u_2(R)=b_R$。在 $\partial Q_R$ 角固定为零时，将 $\Re P_i^k$ 的期望写成 $m_{k,R}(i)$。任意 $I\subset Q_{R/2}$ 的边长至少为 $n^\sigma$ 的格胞有
$$
                 \operatorname{av}_{i\in I}m_{k,R}(i)\asymp u_k(R)
                             \qquad(k=1,2).                         \tag{3}
$$
各固定阶的归一化空间正矩也一致有界。下面只在合法的多项式范围使用结论。所有辅助几何若需扩域或把 $\sigma$ 变小，可在使用旧结果时先扩大原表好事件的要求。

## 从零场的命中到带正场的环

给出[分隔环的有限图证明](../../../ising-to-o-n/work/xy-cft/twoleg/annulus.md#同一份场路上的一枚剂量)的改动。$\mu_h$ 为带非负纵场 $h$ 的实际横向路，端权 $v,v'$ 支撑在 $Q_{Ar}$ 外，质量 $K_h(v,v')$。局部盒 $J_0=Q_r,\ Q=Q_{10r},\ D=Q_{Ar}$ 取[真损失 (1)](reef.md)的固定几何，$f$ 为 $Q$ 的均匀概率，$r$ 二进。假定 $Q_{8Ar}$ 内图完整、$0\le h\le h_r$。有固定的 $\delta_0>0$，使先抽全部纵场路且要求它们不进 $D$，在所余零场表上再读指定横路，得到的未归一测度至少为 $\delta_0\mu_h$，对任一读步列及时间的非负测试都成立。

事实上用[完整格块的保护 (3)–(4)](../../../ising-to-o-n/work/xy-cft/wire/field.md#完整格块的保护)。余表的相位曲率可以用删弱以前的当前表上估，按[原表环曲率](beam.md#结论)及[齐次场定标](../passage/scale.md#结论)，$Q_{5Ar}$ 外的场与 $D$ 给常数界。$Q_{5Ar}$ 内的场只须付出 $\sum h_i m_i(h)\lesssim1$，其中 $m_i(h)$ 是 $\Re P_i$ 的期望。一般地，若 $Q_{Br}$ 内图完整且场至多 $\rho h_r$，则对内半盒边长至少固定小比例 $r$ 的任一均匀窗 $F$ 有
$$
               m_h(F)\le C a_{\lfloor Br/4\rfloor}
                                      +C_B \rho h_r r^3 g_r .      \tag{4}
$$
这是将外角全钉、内场全开，再用[纵向响应](../../../ising-to-o-n/work/lee/response.md)和撤场两点。第一项在各点用中心化的 $B_{\lfloor Br/4\rfloor}(i)$，使其邻域留在完整盒中，再按[硬端小盒 (2)](dock.md)平均，常数不读 $B$。若测量区为 $Q_{5Ar}$ 则用 $Q_{8Ar}$ 中剩余距离同样可做。第二项在给定表的普通全图按窗平均，由[普通磁窗](tail.md)及固定倍率比较。特别 $\delta_0$ 不读稍后缩小的磁化门槛。


对每份保护后的表用[真损失 (1)](reef.md)，按端权求和并改横向单色单位。照[一枚剂量 (7)–(8)](../../../ising-to-o-n/work/xy-cft/twoleg/annulus.md#同一份场路上的一枚剂量)，若 $m_h(f)\le\epsilon_0 a_r$，则对任意给定 $\lambda>0$、$0<t\le1$ 有
$$
 \mu_h(\mathcal P(J_0))
    \le C_\lambda t^{-2}
        [K_h(v,v')-K_{h+(t/a_r) f}(v,v')]
                   +\lambda\mu_h(\mathcal P(D)).                   \tag{5}
$$
具体地，去掉右侧保护事件后，按抽路次序交换把终表的点积换为余图的两倍横向核。两者与有场点积之差至多 $m_h^p(f)^2\le\epsilon_0^2g_r$，只在命中 $Q$ 上支付。初表点积用 $G_h(f,f)$ 上盖。由[同向场的剂量](../../../ising-to-o-n/work/xy-cft/wire/dose.md#新增的同向场)把有场点积的平均下降换成 (5) 第一项。先把 (1) 中的命中误差系数选到 $\delta_0\lambda/2$ 以下，再取 $\epsilon_0$ 充分小，故可用 $Q\subset D$ 收入误差。这里的 $A$ 自始固定。

回到 $L_s$，$v,v'$ 分别支于两端。选大固定 $N_0$，取 $s/(2N_0)\le r\le s/N_0$ 二进，$N=s/r$。在半径 $[3s,5s]$ 的 $r$ 网格中心 $z$ 处，用窗 $f_z$。沿用[随机加场 (9)–(10)](../../../ising-to-o-n/work/xy-cft/twoleg/annulus.md#随机加场使误差落在同一张图上)的权 $c_z$。以半径 $Ar$ 代入该处的命中覆盖，右侧重数换成 $M_A$ 即可，因所用邻居的权比至多 $2^{A+2}$。末项至多 $C_A N^3 2^{-N/3}$，只须 $N_0$ 足够大。取 $\lambda<1/(8M_A)$。在 (4) 先取 $B$ 大到首项足够小，再取 $\rho$ 小到次项也小，最后选 $t$ 小到叠加全部剂量 $(t/a_r)f_z$ 后仍在各测试位置的 $Br$ 邻域满足场上限 $\rho h_r$。这要求 $N_0$ 充分大。

以概率 $p\le 1/2$ 在各位置独立开启剂量，记所加场为 $w_p$。令 $\Phi(p)=E K_{v+v'+w_p}(v,v')$。按 (5) 右侧每点与删除本点时的图相比，误差至多两倍原图命中概率，左侧按横向路逐路单调压低到原图。故由贯穿路至少 $cN$ 次命中及加权覆盖，同所引证明，
$$
                 c N\Phi(p)\le C_\lambda t^{-2}[-\Phi'(p)].
$$
初值按环曲率一致有界，故 $\Phi(1/2)\lesssim e^{-c' N}$。全部剂量开启所得 $w$ 更小化该量，且 $w\le h_r\le C N_0^3 h_s$。由[有背景的角压强 (2)](../../../ising-to-o-n/work/xy-cft/risk/background.md)再把端点场升至无穷即得 (1)。在本段各场、核和窗都保留每点半径，等价于对单位角把该点半径乘入该场、边强及读数。原表上所有半径严格正几乎处处，故硬钉极限可逐张表取。

## 在多项式下端截断替换

固定正整数 $k$。对一组同号正腿 $P$，总数 $k$，位置都在 $Q_{16s}$ 外，当前零场图在 $Q_{16s}$ 内完整。以 $C_{Q_s}$ 表全正钉住此盒。若 $F_s$ 是 $Q_{16s}$ 的均匀概率，则
$$
         C_{Q_s}(P)\lesssim_k a_s^{-k} C(P-k F_s).                  \tag{6}
$$
这里 $kF_s$ 代表独立抽取 $k$ 枚普通腿。等价地，当 $P$ 在 $Q_{R/2}$ 内时可用外壁版
$$
    C_{\partial Q_R}(P)\lesssim_k a_R^{-k} C(P-k E_R),\qquad
                  E_R=\operatorname{Unif}(Q_{2R}\setminus Q_{\lfloor R/2\rfloor}).
                                                                    \tag{7}
$$
外壁版要求 $E_R$ 内完整，若 $P$ 靠近 $R/2$ 可先把壳片取得足够小。也允许远处已锁若干角为单独一枚自由角，$P$ 在那里读单位角。

先由 (1) 在所有 $n^{\sigma/3}\le l\le 2n^C$ 同时取[一次环内替换 (5)](../../../ising-to-o-n/work/xy-cft/winding/replace.md#环内换一次)的误差系数 $\epsilon'$，充分小固定。按[缩盒递归](../../../ising-to-o-n/work/xy-cft/winding/replace.md#可缩小的待处理盒)，在余项次数为 $j$ 的叶上，所有处理过的硬端尺度至少为 $\eta^j s$，$\eta>0$ 只依赖 $k$。降到 $n^{\sigma/3}$ 以下就把硬端删去，将邻点纵场按跨边补入，剂量至多 $6\beta$，再补回原图。此步有
$$
        \eta^j s<n^{\sigma/3}\le s^{1/3},\qquad
              s^3\le \eta^{-9j/2} .
$$
故所有软源最大剂量至多 $C_{k,T}\eta^{-5j}/(s^3a_s)$。叶数至多 $D_k^{1+j}$，预先取 $D_k\epsilon'\eta^{-5k}<1$ 即可求和。各明腿所接软源仍按[直接接到的场腿 (7)](../../../ising-to-o-n/work/xy-cft/winding/replace.md#每次只保留有明腿直接到达的支撑)支付，恰把位置上的半径带入 $C(P-kF_s)$。外壁版先按[外壳分片](../../../ising-to-o-n/work/xy-cft/winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)只留至多 $k$ 片，初始盒径为 $R$ 的固定比例，取整费用由上述指数 $5$ 的余量吸收。无需零场角图的逐表反射正性。


## 求上盖时只用相近的幂次

证 (2) 的上盖。先取 $R^{1-\xi}\le s\le R/10^4$，$\xi>0$ 待定。在两端分别用 (6)、(7)，同[接线的两次替换 (4)](../../../ising-to-o-n/work/xy-cft/wire.md#各换一端)，补回全格得
$$
                 \tau_k(s,R)\lesssim_k
                  (a_s a_R)^{-k} C_a(kF_s-k E_R).
                                                                    \tag{8}
$$
$C_a$ 是原表在零场完整角图的带半径读数。取 $k=1,2$，有
$$
                C_a(F_s-E_R)\lesssim g_R,\qquad
                C_a(2F_s-2E_R)\lesssim b_R g_R/d_s .              \tag{9}
$$
给出单表估计的细节。先取小固定 $\eta_0>0$，再取 $\xi\ll\eta_0$。两个窗内的同号点对若距离小于 $R^{1-\eta_0}$，其体积比例为 $O(R^{-3(\eta_0-\xi)})$。异号距离总是 $\asymp R$，按复 Wick 及[普通正矩](unit.md)只付 $R^{o(1)} g_R^2$。其它位置用边长 $R^{1/3}$ 的格胞放大，仍保留半份分离距离及原有同号直径上盖的常数倍。由[给定表的格胞 (1)](ledger.md)未定标的单项版，按原阶数 $k$ 以 $g_R^k$ 作单位，平均误差为 $O(R^{-c})$，$c>0$ 可在选小 $\xi$ 以前固定。真四点由[同号二枚组 (2)](spar.md)取 $h\downarrow0$ 的版本上估。把内侧两枚正腿作为一组，外侧两枚负腿作为另一组，组间距为 $c_0R$，内组直径至多 $32s$，故得 $C b_R g_R/d_s$。真二点直接用位置比较。因 $d_R/d_s\gtrsim(s/R)^{1/2}$，预取 $\xi$ 足够小可吸收两项误差，得 (9)。

代入 (8) 即为 (2) 的两项上盖。$s>R/10^4$ 直接用一。一般 $n^\sigma\le s<R\le n^C$ 可插入个数至多 $O_{\sigma,C,\xi}(1)$ 的中间壳，使相邻档满足所用的幂下限。用[共同转角的乘积 (3)](../../../ising-to-o-n/work/xy-cft/wire.md#两张角表的共同转角)，比例逐项相消即得全区间。删弱图上的上界由补图 Ginibre。

## 格胞的硬端磁化

(7) 的证明允许把 $E_R$ 缩到 $Q_{7R/4}\setminus Q_{\lfloor3R/4\rfloor}$ 上的均匀概率，下文即取缩窗。$i\in I\subset Q_{R/2}$。由 (7)
$$
                  m_{k,R}(i)\lesssim a_R^{-k} C_a(ki-k E_R).
$$
对 $k=1,2$，右侧除以 $u_k(R)$ 后在 $I$ 上有所有固定阶空间正矩。事实上 $k=2$ 时先去掉距离小于 $R^{1-\eta_1}$ 的两个外腿，$\eta_1>0$ 充分小。其贡献逐 $i$ 至多 $C R^{-3\eta_1+o(1)}$ 个单位，用[同号外腿可近的三点正矩](quartet.md#结论)。其余部分以固定阶 Jensen 后分格，$I$ 及每座外端小胞的边长可取 $n^{\sigma'}$，$0<\sigma'\ll \sigma$。用[重复词 (4)](shale.md)于 $h=n^{-B}$，$B$ 固定充分大，如[二次时间 (8)](reef.md#二次时间只需两处二荷)上估当前表的正次幂。取最小分离 $l=R^{1-\eta_1}/2$，而[真图上盖 (2)](spar.md)仍可把两个同号外腿看作一组，以 $R$ 的固定比例作组间距离，故真高度至多 $C b_Rg_R$。重复词的残差有固定负幂乘 $(b_lg_l)^p$，$p$ 是所取固定阶。该负幂在 $l\ge R^{1/2}$ 时可统一预定，选 $\eta_1$ 更小足以吸收。$k=1$ 时直接取组距 $cR$。

下盖取另一座边长 $R/2$ 的格胞 $I'$，位于距 $Q_R$ 至少 $4R$ 处，中心为 $z$，所有距离也不超过 $10R$。在全图用[格胞 (1)](ledger.md)和普通、二荷的真下盖，有
$$
  c u_k(R)^2\le \operatorname{av}_{i\in I,j\in I'} C_a(ki-kj)
      \le \left(\operatorname{av}_{i\in I}m_{k,R}(i)\right)
           \left(\operatorname{av}_{j\in I'}m_{k,R}^z(j)\right).
$$
对所给小 $\sigma$ 可在该格胞估计用边长 $R^\nu$，$\nu$ 取更小固定数。末步先给定两座不交大盒的壁角，由条件独立和[任意角与全正比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。$m^z$ 表在 $z+Q_R$ 读。已得 $I'$ 的上盖，故有 (3)。

最后取 $I\subset Q_{s/2}$，边长为 $s$ 的固定比例。在 $Q_R$ 先给定 $\partial Q_s$ 预测 $P_i^k$，这是第 $k$ 荷的函数，模长至多 $m_{k,s}(i)$。对该预测用[共同转角 (2)](../../../ising-to-o-n/work/xy-cft/wire.md#两张角表的共同转角)，得
$$
       m_{k,R}(i)\le \tau_k(s,R) m_{k,s}(i).
$$
按 (3) 的格胞版本平均，补全 (2) 下盖。

由[相对角 (2)](../../../ising-to-o-n/work/lee/phase/angle.md#定理)，在两端相隔足够大倍率时，角曲率至多 $C\tau_1(s,R)\lesssim (s/R)^{(1+\delta)/2}$。这是严格超过平方根的幂。相位核中用单位角，场和真实磁窗才带半径。
