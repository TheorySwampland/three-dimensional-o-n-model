# 两根任意弱腿的直连桥在两座指定格胞都留下正时间

**研究推导，待复核。** 取[把报告留在远胞](remote.md#结论)的条件。三维零场最近邻，$N=3,4$，偶周期磁化率端点先取原温度的周期热力学极限，假设 W，取 $3/2<\rho<2$ 宽二荷纪录、严格向外幂和有效图列 $q$。取有效区内紧含的盒子 $D$，给定正磁窗 $F$ 及两根任意非负弱腿 $P,W$，按 $V_q(P,F)=V_q(W,F)=1$ 归一。$m_s=s^3 b_s$，$S_i=z_i/\sqrt{g_s}$，$d\ell=s^{-3}\#$，$z_i$ 在当前图含实际半径。普通体积磁窗 $f$ 表 $z_f=\int S_i f(i)d\ell(i)$。写
$$
       h_{U,s}(i)=\langle z_U\bar S_i\rangle_q,\qquad
       B_i(U,V)=\frac{\langle z_U z_V\bar z_i^2\rangle_q}{2 b_s}.
$$
当 $U=i$ 表普通单点腿时下文用 $S_i$ 作参数，免去定标的歧义。

## 结论

给定 $D$ 内两座有内部的开盒 $I,J$，可以事先任意指定。若
$$
  \liminf_s \max_{U,V\in\{P,W\}}\iint_{D^2}
            \langle z_U z_V\bar S_i\bar S_j\rangle_q\,
                                  d\ell(i)d\ell(j)>0 ,
$$
则存在 $c>0$ 使
$$
 \boxed{\qquad
       \liminf_s\mu^q_{P,W}
                \{ T_I\ge c m_s,\ T_J\ge c m_s\}\ge c .
       \qquad}                                                     \tag{1}
$$
测的是**同一条**直连桥。还原两根外腿的原始单位，质量下界乘 $V_q(P,F)V_q(W,F)$，时间门槛不变。这里允许直连桥相对这个单位的总质量无界。与[一次杀死量](remote.md#结论)相比，(1) 排除了总量很大的短时间累加。没有指定两盒的访问顺序。

以下把 $I,J$ 缩为法向互离的内盒。反设存在一列 $\eta_s\to0$ 使 (1) 左边以 $\eta_s$ 为时间门槛时趋零。给定 $M$，将位置限在
$$
       G_M=\{h_{U,s},B_{\cdot}(U,F)\le M,\ U=P,W\}.
$$
由[两次标签交换 (2)](visit.md#逐点留住两条普通行)有
$$
  \iint_{(I\cap G_M)\times(J\cap G_M)}
       \frac1{b_s^2}\int T_i T_j\,d\mu^q_{P,W}\,d\ell(i)d\ell(j)
                                                \longrightarrow0 .  \tag{2}
$$
事实上某盒时间小于 $\eta_s m_s$ 的部分用 $\eta_s$ 乘另盒的截集一次矩，其余用四次矩及所设质量趋零。以下只用 (2)。

## 第一座盒里的真一访

取两根的普通行和一访行几乎处处收敛的子列，极限普通行为 $h_U>0$，$B_i(U,F)$ 的极限为 $\alpha h_U p_F>0$，其中 $p_f=G*f$，$\alpha=1/\sqrt2$。对 $U_*=(P+W)/2$ 再取[球面核 (1)](dust.md#结论)的弱一次极限 $Q_*$。由假设与非负性，$Q_*$ 非零。它的局部对角 $q_*(x)$ 在 $D$ 几乎处处严格正。

确实，[远胞报告 (4)](remote.md#缩近一端)的证明对每个共同微分点给出，凡 $q_*(x)=0$ 都有 $Q_*(z,x)=0$ 于几乎每个 $z\in D$。那里可逐个有理互离盒使用，并不先需要整体对角为零。若存在这样的点，由 Gram 表示有 $\langle u_*(z),u_*(x)\rangle=1$ 几乎处处，向量模不超过一，故 $u_*(z)$ 几乎处处是同一个单位向量，矛盾。

于是[一侧缩近](apex.md#结论)给 $\liminf B_i(U_*,U_*)>0$ 几乎处处。又
$$
     B_i(P,P) B_i(W,F)\le2 B_i(P,W) B_i(P,F)
$$
及互换两端的式子成立，由[相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)。所以 $\liminf B_i(P,W)>0$ 几乎处处。故可固定 $M_0<\infty,\ c_0>0$，使
$$
   E_s=\{i\in I\cap G_{M_0}:
           h_{P,s}(i)\ge c_0,\quad A_i:=2 B_i(P,W)\ge c_0\}
$$
的体积有正底。此处以及下文 $B_i(P,W)$ 在截集上有上界，由同一相对方向以 $F$ 为中间腿。

## 两行的前三个坐标

取 $j\in J$。用 $f$ 表第二盒中一枚固定非负光滑窗，支撑与所读的 $j$ 有正法向间隙。沿用[两臂的两种编号](../frame/tiling.md#三枚真点)。定义
$$
  P_i(j,f)=\frac{2}{b_s}\int T_i\,V_{q'}(S_j,f)\,d\mu^q_{P,W},
$$
其中 $q'$ 是直连桥的末图。用 $X_i(j\mid f)$ 表两臂分别去 $S_j,f$，**只在通向 $S_j$ 的一条上**读 $2T_i/b_s$，对两种端点分配求和的共表质量。于是 $X_i(j\mid f)$ 对分隔号两边的终腿分别线性，且
$$
 \frac{\langle z_P z_W\bar z_i^2 z_f\bar S_j\rangle_q}{b_s}
                        =P_i(j,f)+X_i(f\mid j)=:Z_i(j,f).
                                                                    \tag{3}
$$
依据哪根正腿接 $\bar S_j$ 分组即知。再令
$$
 R_{ij}(f)=\int\frac{\langle z_i^2\bar z_j^2\rangle_{q'}}{b_s^2}
                                       d\mu^q_{P,f},\qquad
 S_{ij}(f)=\frac4{b_s^2}\int T_{i\to j}\,d\mu^q_{P,f}.
$$
这里 $R$ 的 $q'$ 改为单弱桥的末图。按[末图恢复 (6)](../frame/restart.md#末图的平面荷)及[两位置绝对误差](rowwise.md#结论)，对 $i,j$ 的联合一次绝对误差有
$$
 \begin{aligned}
    R_{ij}(f)&\simeq G_{ij}^2 h_P(f),\\
    S_{ji}(f)&\simeq 2 h_{P,s}(j) G_{ij} p_f(i),\\
    S_{ij}(f)&\simeq 2 h_{P,s}(i) G_{ij} p_f(j),
             \qquad G_{ij}=G(i/s-j/s),\quad h_P(f)=\int h_P f .
 \end{aligned}                                                     \tag{4}
$$
这是用了 $2\alpha^2=1,\ 4\alpha^2=2$ 的地方。

在 $i\in E_s,\ j\in J\cap G_M$ 的上述分离区域，两行
$$
       (X_i(j\mid f),X_i(f\mid j),P_i(j,f)),\qquad
                 (R_{ij}(f),S_{ji}(f),S_{ij}(f))                   \tag{5}
$$
的每个二阶子式在联合一次绝对误差下趋零。说明如何应用[同向引理](../frame/ray.md#定向的颜色)。取该文的 $U$ 和[三种零方向](../frame/tiling.md#缺一枚外腿与缺一枚内腿) $a,b,c$，相互内积一。用
$$
  \nu(H)=\frac{\langle U_a(P)U_b(i)^2 U_c(j) H\rangle_q}
                          {b_s\sqrt{g_s}},\qquad
  A=U_a(W),\quad B=\frac{\sqrt{g_s}}{b_s}U_c(j),\quad T(d)=U_d(f).
$$
$i,j$ 两处在 $U$ 中用原始格点腿。按 $[a,d],[b,d],[c,d]$ 取坐标，$-\nu(A T(d))$ 和 $-\nu(B T(d))$ 为 (5)，而 $-\nu(A B)=4\int T_i T_j\,d\mu^q_{P,W}/b_s^2$。这是实色配对及[真实时间切口](../traceaxis/active.md#普通链的绝对时间)。各个 $i,j$ 的背景值严格正，或先在有限图补任意小的正边。

核对上界。固定 $f$ 和间隙后，(5) 第二行按[末图恢复第一步](../frame/restart.md#末图的平面荷)一致有界。第一行中按[指定一对的剥取](../larger/ordinary.md#背景与普通响应)有
$$
    X_i(j\mid f)\le
     2\{V_q(P,f) B_i(W,S_j)+V_q(W,f) B_i(P,S_j)\}.                 \tag{6}
$$
同样可互换 $j,f$。$B_i(U,S_j)$ 在 $i\in E_s$ 上有一致上界，按相对方向以 $F$ 为中间腿，$i,j$ 有固定间隙。对 (3) 的 $P_i(j,f)$ 剥去指定 $S_j,f$ 对即可。$-\nu(T(e)^2)$ 的上界只涉及一根 $P$、一枚真二荷 $i$、一枚普通格点 $j$ 和两枚 $f$。在实配对中给 $i$ 两腿同号，其余按配法转为平面荷，先剥去一对不含 $i$ 的普通腿，余下的 $B_i$ 用上述界。固定窗之间的二点、$j$ 与 $f$ 的二点均有界。于是 (2) 和同向引理给出子式结论，若失败可取子式不消失而 $-\nu(A B)\to0$ 的点对列。

## 在另一座盒内换两枚近端

取 $J$ 内 $h_P,h_W$ 的共同 Lebesgue 点 $y$，两值均有限严格正。沿[向内合格半径](../frame/fan.md#相隔很远的尺度) $r\downarrow0$，在 $y\pm r e_1/4$ 各放半径 $r/16$ 的小球，记作 $J_1,J_2$。各取一枚光滑概率窗 $f_1,f_2$，密度至多 $C/r^3$。两球间的磁核一致可比于 $G(r)\to\infty$。先固定 $r$ 送格距，此后才缩小 $r$。称 $j\in J_1$ 合格若它在 $G_M$ 且
$$
                   |h_{P,s}(j)/h_P(y)-1|\le1/20.
$$
$M$ 充分大固定，由行的一次强收敛和微分定理，按 $f_1$ 计不合格质量在两重极限为零。$J_2$ 同理。

令 $f=f_2$。对合格 $j\in J_1$，$i\in E_s$，(4) 右端第一项有固定正底，第二项与第一项之比至少为 $3/2$。因为 $p_f(i)/G_{ij}$ 一致趋一，$h_P(f)\to h_P(y)$。第三项至多 $C G(r)$。此处和下一段的常数可取与小 $r$ 无关。第一行的两个 $X$ 都一致有界，由 (6) 及 $h_P(f),h_W(f)$ 有界。故由 (5) 的子式得到
$$
  X_i(f\mid j)\ge\tfrac32 X_i(j\mid f)-o(1),\qquad
                Z_i(j,f)\le C G(r) X_i(j\mid f)+o(1).             \tag{7}
$$
误差均指固定 $r$ 下按 $d\ell(i)f_1(j)d\ell(j)$ 的一次绝对误差。第二个不等式先以第一坐标分别控制第二及第三坐标，替换 $R_{ij}$ 时允许用 $P_i(j,f)$ 的依 $r$ 上界。

还有一致下界 $Z_i(j,f)\ge c G(r)$。为此记
$$
         L=\langle z_P\bar S_i z_f\bar S_j\rangle_q .
$$
两次[四标签三角](../../large-charge/labelexchange.md#三角不等式)给
$$
 \begin{aligned}
  \sqrt L
    &\ge\sqrt{h_{P,s}(i)V_q(S_j,f)}
                         -\sqrt{h_{P,s}(j)V_q(S_i,f)},\\
  \sqrt{h_{P,s}(i) Z_i(j,f)}
    &\ge\sqrt{A_i L}
        -\sqrt{\langle z_P z_W\bar S_i\bar S_j\rangle_q
                                           \,2B_i(P,f)} .
 \end{aligned}
$$
第二次冻结 $z_P\bar S_i$，将另一枚 $i$ 腿上的 $g_s/b_s$ 计入含重复 $i$ 的表。两处误差均有界，末项用普通配对和 $B_i(P,S_k)$ 在 $k\in J$ 的上界。$V_q(S_j,f)\gtrsim G(r)$ 由分离角词。故一致下界成立。与 (7) 合用得
$$
    \liminf_s \int_{E_s}d\ell(i)
                    \int_{J_1}X_i(j\mid f_2) f_1(j)d\ell(j)\ge c'>0
                                                                    \tag{8}
$$
对所有充分小的合格半径成立。

记 (8) 下极限内的量为 $U_{12}$，互换 $1,2$ 得 $U_{21}$。在 (7) 第一式积分，右边放开合格限制至多损失 $o_r(1)$，因为 (6) 对全部 $j\in J_1$ 有与 $r$ 无关的上界。左边放开限制后按两个终窗的线性恰为 $U_{21}$。交换两球再做一次，得
$$
       U_{21}\ge\tfrac32 U_{12}-o_s(1)-o_r(1),\qquad
       U_{12}\ge\tfrac32 U_{21}-o_s(1)-o_r(1).
$$
先取格距再取半径即与 (8) 矛盾。这就证明 (1)。两个盒之间不需要新的有效性。所用三枚位置仍在同一张已给出的有效图上读出。
