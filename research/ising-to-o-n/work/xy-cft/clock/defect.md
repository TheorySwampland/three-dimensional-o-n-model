# 条件独立重抽后落在真律零区的概率

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，任一方差单位磁聚点和相应格距超滤。使用[小孔在磁空间以外的热范数和同层配对](../operator/annular.md)、[预读后的条件核 (5)](../surplus/row.md#先取初始端的矩)、[局部相位](../screening/local.md)、[两孔坐标](../armmotion/product.md)及[全局对角群](../comparison/symmetry.md)。不要求 W。下文的重抽用**真实条件律**。只在证明时改用两份依阶数而定的局部参考律。

## 结论

设 $D,E$ 是同一时层的两只正则开坐标方片，边长 $r_D,r_E$，相距至少 $a\ge 20\max(r_D,r_E)$。在两孔坐标中，$c$ 是两孔余面的磁角记录，$x$ 和 $y$ 分别表示给出 $c$ 后 $D,E$ 的磁坐标。用
$$
 \begin{aligned}
     p&=p(dc)\,p_c(dx\,dy),&
     q&=p(dc)\,p_c^D(dx)\,p_c^E(dy),&
     k&=dp/dq .
 \end{aligned}
$$
两孔的条件投影正则性和控制圈的选择按[两孔坐标 (1)](../armmotion/product.md#坐标)。$p$ 在这里表示真律，磁投影在 $L^2(q)$ 中为 $\mathbf1_{\{k>0\}}$。取[小接线幂](../smoothing/pin.md) $\gamma>1/2$，则对每个 $0<b<4\gamma$，
$$
     \boxed{\qquad
         q\{k=0\}\le C_b\left(\frac{r_D r_E}{a^2}\right)^b .
           \qquad}                                                  \tag{1}
$$
若 $v$ 是任一群成员在 $D$ 附近的模一局部实现，且其支撑与 $E$ 正离，则 $v=v(x,c)$。令 $x,x'$ 给定 $c$ 后按 $p_c^D$ 独立取样。有
$$
   \boxed{\qquad
      \Pr\{v(x,c)\ne v(x',c)\}\le q\{k=0\}.
     \qquad}                                                       \tag{2}
$$
这里实现的区域须含 $D$ 的正宽控制圈。对任意有限或可数多个这样的局部实现，左边可换成至少一枚实现的取值有别的概率。特别是给定 $c$ 后的条件方差有相同阶的平均上界。固定 $E,a$ 时取 $b>2$，在一批两两不交的 $D_i$ 上分别使用 (1)，其和至多为
$$
             C_b (r_E/a^2)^b\,
                (\max_i r_{D_i})^{b-2}\sum_i r_{D_i}^2 .
$$
每项使用的是各自两孔的余面。尚未把它们同时换成删去全部小片后的同一份余面。

## 依阶数选择的局部密度

固定 $u>0$。在格距 $1/n$ 的真实整面律 $p_n$ 上，记 $z$ 为两孔余面的全部真角，$x,y$ 暂指格点真角。对 $D$ 取中宽环 $J_D$，可用同心四倍片减去 $D$。设 $L_D$ 是四倍片外的整面，$s$ 为该处真值，$j$ 是 $J_D$ 的真值。写
$$
 \begin{aligned}
    d_j(x)&=\left(\int p_n(x\mid j,s)^{1+u}\,p_n(ds\mid j)
                                              \right)^{1/(1+u)},\\
    D_j&=\int d_j(x)\,dx,\qquad
    m_D(x\mid j)=d_j(x)/D_j .
 \end{aligned}
$$
$dx$ 是 $D$ 上逐点 Haar 概率。$E$ 端以同样方法取 $m_E$。在每个固定格距两者有界且严格正，有限能量即可。对调[条件核 (5)](../surplus/row.md#先取初始端的矩)的输入输出，以外面 $L_D$ 为输入，$D$ 为输出，预读 $J_D$。该文的秩逼近对调后仍成立，行缩入和 Auerbach 估计不分方向。故有
$$
      E_{p_n}\left(\frac{p_n(x\mid j,s)}{m_D(x\mid j)}\right)^u
                         = E_{p_n}D_j^{1+u}\le C_u .                \tag{3}
$$
间隙为固定比例，常数与物理边长无关，允许先固定它再取充分大的 $n$。给定的资料减少但仍含 $j$ 时，等式左边只会减小，因对条件密度的 $1+u$ 次幂可用条件 Jensen。

在每份 $z$ 上置
$$
  m_z(x,y)=m_D(x\mid j_D)m_E(y\mid j_E),\qquad
  w_z(x,y)=\sqrt{m_z(x,y)/p_n(x,y\mid z)} .
$$
将 $p_n(x,y\mid z)$ 写成 $p_n(x\mid z)p_n(y\mid z,x)$，由 (3) 和 Cauchy 即得
$$
                            E_{p_n} w_z^{-u}\le C_u .               \tag{4}
$$
第一因子用减去 $y$ 后的条件，第二因子用全部条件。这里没有要求真实的本圈预测本身有任意阶的密度比矩。

## 从两次量子插入到真实重抽

先取群成员 $V$，在 $D$ 的五倍片上按[局部实现 (1)](../screening/local.md#取掉远框外的相位)取一枚实现 $v$，支在六倍片。取其只读该处真角的一致有界磁代表 $v_n$，可以逐点取模一。实际上在稍大框内对真空作有界强逼近并逐格对角选取，模一化的二阶误差趋零，见[两份实现的边带](../screening/local.md#两份局部实现只在边带相差)。特别 $v_n$ 不读 $y$。

令 $T_{D,n},T_{E,n}$ 为两孔分别投到 $\sqrt{m_D},\sqrt{m_E}$ 的秩一投影，各由自己的环控制。它们逐点核非负且范数为一。写 $T_n=T_{D,n}T_{E,n}$。用[平面平方根表示](../../ising-ii/plane.md)，记 $l=(x,y)$，$l'=(x',y')$，$P_z(dl)=p_n(dl\mid z)$。有精确等式
$$
 \begin{aligned}
     \mathcal J_n
       &=\langle\Omega_n,T_n\Omega_n\rangle-
                   \langle v_n\Omega_n,T_n v_n\Omega_n\rangle\\
       &=\frac12\int |v_n(x,z)-v_n(x',z)|^2 w_z(l)w_z(l')
                    \,P_z(dl)P_z(dl')\,p_n(dz).
 \end{aligned}                                                       \tag{5}
$$
此处的 $P_z$ 是给定真余面时**同一次**两孔的真实联合预测。由于两张带控制圈的片正离，[同层乘法 (1)](../modular/duality.md#全部有限能量)给 $T_n$ 在物理真空生成空间的压缩恰为两份压缩的乘积。$v_n\Omega_n$ 强代表 $v\Omega$。因 $v$ 在第一处实现 $V$ 并与第二处交换，由[同层双小孔估计 (2)](../operator/annular.md#三个结论)得
$$
              0\le\lim_{\mathscr U}\mathcal J_n
                   \le C (r_D r_E/a^2)^{4\gamma}.                 \tag{6}
$$
这里可用 $a$ 的固定倍数作实时间空档，常数吸收两控制圈的固定放大。不必先证明这两枚特殊参考投影的原格代表保持物理空间。

令 $0<\theta<1$，先定 $u=2\theta/(1-\theta)$ 再选上面的参考。对 (5) 用 Hölder 撤掉 $w_z(l)w_z(l')$，用 (4) 分别控制两槽的负矩，得
$$
       E_{p_n}\operatorname{Var}(v_n\mid z)
        =\tfrac12 E_{z,l,l'}|v_n(x,z)-v_n(x',z)|^2
        \le C_\theta \mathcal J_n^\theta .                          \tag{7}
$$
确实第二份 Hölder 因子中相位差至多二，两份负幂各为 $\theta/(1-\theta)$，再用一次 Cauchy 即可。余面的投影正则性将左边送到 $E_p\operatorname{Var}(v\mid c)$。对 $b=4\gamma\theta$，(6)–(7) 的常数与群成员无关。

## 同时辨认全部相位

在 $L^2(q)$ 中，$V$ 是模一乘子。$v^*V$ 仍是乘子且与 $D$ 内由本圈控制的[严格正秩一投影](../armmotion/product.md#两次局部重抽给出严格正的测试)对易。因此 $v^*V$ 只读 $y,c$，写成 $\overline{w(y,c)}$。这一步可以使用原本的控制圈任意缩入实现区域。由于 $V\Omega=\Omega$，
$$
          V=v(x,c)\overline{w(y,c)},\qquad
          v(x,c)=w(y,c)\quad p\text{ 几乎处处}.
$$
给定 $c$ 后两边相位在各自真边缘下同分布。于是
$$
       \int(1-\Re V)\,dq=1-E_p |E_p[v\mid c]|^2
                       =E_p\operatorname{Var}(v\mid c)
                       \le C_b(r_Dr_E/a^2)^b .
$$
这对每个 $V$ 成立。由[共同不动空间 (8)](../comparison/symmetry.md#从有限表取出酉)，群的有限凸组合可弱逼近磁投影。在 $L^2(q)$ 用常函数一测试，极限左端恰是 $q\{k=0\}$，得 (1)。

对于 (2) 的任意局部实现只需最后一节的分解，不要求它实现到五倍片。取给定 $c$ 后独立的两份真样本 $(x,y),(x',y')$。若 $v(x,c)\ne v(x',c)$，则 $v(x,c)\ne w(y',c)$，从而 $k(x,y',c)=0$，所用例外在这份交叉乘积下为零。交叉样本 $(x,y',c)$ 的分布就是 $q$，给出 (2) 及可数族版本。

## 一端是整个外部

取内方片 $D$，外框 $C$ 是同心方片，边长分别为 $r,R$，$R\ge 40r$。令 $E=\Pi\setminus C$、$Z=C\setminus D$。在[三份连续记录](../fixed/turn.md#三份连续记录)上仍写 $x,c$ 为 $D\cup Z$ 的记录，$y,c$ 为 $E\cup Z$ 的记录，$c$ 为 $Z$ 的记录。取同时满足该文和[局部投影循环性](../cofinal/rotate.md#同一枚正投影的两种坐标)的正则几何，允许两半径在预设的开区间内几乎处处选取。照上面定义 $p,q,k$。有
$$
        \boxed{\qquad q\{k=0\}\le C_b(r/R)^b,\qquad 0<b<4\gamma .
                 \qquad}                                         \tag{8}
$$
而且 (2) 仍成立，只需 $v$ 的支撑紧含在 $C$ 内，并在 $D$ 的一个正宽邻域内实现相应群成员。原格给定 $Z$ 的条件积记作 $q_n$，则对于任意整面真角事件 $F_n$，
$$
      p_n(F_n)\longrightarrow_{\mathscr U}0
        \quad\Longrightarrow\quad
          \lim_{\mathscr U}q_n(F_n)\le C_b (r/R)^b .               \tag{9}
$$
特别是右侧常数与所选事件无关。这里先固定两半径再取超滤，不能据此断言某一固定半径比时的反向一致绝对连续。

先验证整个外部也有
$$
        J\mathcal K_0=L^2(q),\qquad J\Omega=\sqrt k,\qquad
        J\mathcal H=\mathbf1_{\{k>0\}}L^2(q)                         \tag{10}
$$
的坐标。$J$ 为乘 $\sqrt{k_n}$ 的原格酉的超积。[条件振幅 (2)](../fixed/turn.md#条件振幅没有额外变量)及该文三份记录的生成性给后两式，$L^2(q)$ 仍是两侧有界磁函数乘积的闭线性包。取 $T_D^0$ 为用**整个** $Z$ 作控制圈的原格真条件平方根投影，$\xi=[T_D^0]\Omega$。由[同一枚正投影](../cofinal/rotate.md#同一枚正投影的两种坐标)，$\xi$ 在 $\mathcal K_0$ 内，且 $\mathcal D\xi$ 在其中稠密。另一方面，在 $L^2(q_n)$ 中该投影就是把 $x$ 按给定 $z$ 的条件边缘积分，故
$$
               J\xi=\int\sqrt{k(x,y,c)}\,p_c^D(dx)>0
                                          \quad q\text{ 几乎处处}.
$$
等式先对条件振幅的有限和使用单侧条件投影，再在二阶中取极限。正性用每一行在 $x$ 方向积分 $k$ 得一。

两侧有界磁函数的实际乘子保持 $\mathcal K_0$ 并属于 $\mathcal D$。内侧用有界框，外侧因漏掉 $D$ 中固定小片，用[两侧的磁代表](../armmotion/product.md#两侧的磁代表)在另两只**有界**孔的图上认出。故 $J\mathcal K_0$ 包含 $J\xi$ 乘全部两侧有界磁乘积，由严格正性包含 $L^2(q)$。反过来，依[任意小片的磁乘子生成](../cofinal/grid.md#结论)及[任意聚点的输入](../cofinal/open.md)，$\mathcal D$ 由直径远小于 $D,E$ 间隙的有界磁角乘子生成。每枚都可放在 $D\cup Z$ 或 $E\cup Z$，在 $L^2(q)$ 上保持这一子空间。由 $\mathcal D\xi$ 稠密得反向包含，证明 (10)。

现在取外端底测度为 $y$ 在原格的真边缘，内端和 $z$ 仍用有限 Haar 乘积，参见[外侧试验 (3)](../fixed/turn.md#一份受中间角控制的外侧试验)。$m_D$ 仍按 (3) 选。外端以 $C$ 减去同心半边长片所得的环为 $J_E$，以这只半边长片为输入，$E$ 为输出，按同一公式取 $m_E$。此时[条件核 (5)](../surplus/row.md#先取初始端的矩)本来就允许整个外部为输出。由有限内端的有限能量，各条件密度相对外端底测度在每个格距均严格正且有界。(3)–(5) 原样成立。外端秩一投影属于以 $J_E$ 为控制的整外部因子。其单次压缩在略放宽的开外部物理网中，见[整补因子的截断](../pulserow/far.md)。用[同层乘法 (1)](../cofinal/multiply.md)及[水平投影 (1)](../armmotion/boost.md#水平投影与物理网)，两端压缩可相乘，交换空档长度至少为 $R$ 的固定正倍。因此只对内端用[同层估计 (2)](../operator/annular.md#三个结论)，(6) 改为
$$
               \lim_{\mathscr U}\mathcal J_n\le C(r/R)^{4\gamma}.
$$
(7) 及其后面的群平均给出 (8) 和 (2)。这里将 $v^*V$ 认作只读 $y,c$ 时，可取 $D$ 外任一严格较小的正则控制圈 $J_0$。对应真条件根在 $x$ 槽为严格正向量，因其平方是 $p_n(dx\mid J_0)/p_n(dx\mid z)$ 的极限。[漏掉另一片的反向比较 (9)](../screening/third.md#条件只给有界矩形环)可先在 $E$ 内漏一片，再投到 $D,Z$。[分离条件密度的磁性](../cofinal/reset.md#分离两侧条件密度的磁性)与[正根的极限](../armmotion/product.md#两次局部重抽给出严格正的测试)的同一截断给严格正性及秩一作用。

最后 $\sqrt{k_n}$ 在 $q_n$ 下依分布收敛到 $\sqrt k$，由 (10) 所用的条件振幅和有限表收敛即得。对任意 $\delta>0$，
$$
        q_n(F_n)\le q_n\{k_n\le\delta\}+\delta^{-1}p_n(F_n).
$$
先取超滤再送 $\delta\downarrow0$，即得 (9)。
