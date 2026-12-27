# 两个正交镜面上的支撑比较

**原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$。取原格坐标 $(t,x,z)$，令 $\vartheta,\rho$ 分别翻转 $t,x$。$P$ 为全格律，$\Pi$ 为 $t=0$ 的真角，$\Gamma$ 为 $x=0$ 的真角。使用[带删键的物理向量](outside.md)、[真面的空间反射](../cofinal/mirror.md)和[局部真空循环](../cofinal/open.md)。不要求 W 或磁空间等于物理空间。这里特意保留两个不同的平面，分开读支撑和作 Cauchy。

## 在另一镜面上加任意有界乘子

设 $D$ 为 $Q_n\cap\{x\ge cn,\,t\ge cn\}$ 内一批删弱，$0<c<1$ 固定，$b_D$ 为相对于 $P$ 的归一化密度。$0\le G\le1$ 只读 $\Gamma$ 的 $t\ge0$ 部分，可以依赖 $n$，允许整块无界半面。记
$$
                \eta=E_P[G\mid\Pi],\qquad
                \eta_D=E_P[G b_D\mid\Pi].
$$
沿任一磁聚点及相应格距 $1/n$ 的自由超滤，记 $e_0$ 为到物理真空生成空间 $\mathcal K_0$ 的投影，
$$
            w=e_0[\eta],\qquad w_D=e_0[\eta_D].
$$
两列二阶有界，后者用 $0\le\eta_D\le E_P[b_D\mid\Pi]$ 及[删键配分交比 (2)](outside.md#中面以外和中面外部)。取物理 $x>0$ 轴楔代数 $M$、模共轭 $J$。则
$$
        \boxed{\qquad w\in\mathcal P_M,\qquad
                  w_D\in\overline{M w} .\qquad}                    \tag{1}
$$


这里 $\mathcal P_M$ 表由 $Y JYJ\Omega$ 的闭正锥给出的标准形式自然锥，$Y$ 可取 $M'$，见[物理楔的模共轭 (1)](../cofinal/mirror.md#物理轴楔的模共轭就是真面反射)。第二项不要求 $w_D$ 仍为自然锥向量。若 $w=0$，则 $w_D=0$。

为证 (1)，先对有正空间余量、紧含 $x<0$ 半面的实际零时量子算子 $Y$，在 $\Gamma$ 上给出全部真角。令 $\Psi(Y)$ 为负 $x$ 半空间中对零时刻插入 $Y^*$ 的条件积分，约定使无插入时 $\Psi(1)=1$。具体先用[整数切口](slit.md#结论)中相对于原实零时角的振幅 $Z(Y^*)$，取
$$
                     \Psi(Y)=E_P[Z(Y^*)\mid\Gamma].
$$
连续有限秩核即可。$Z(Y^*)$ 可在 $Y$ 的支撑加一格邻域中读取，因而仍严格在负 $x$ 半空间。由[两个方向的整面分隔](../../ising-ii/plane.md#整层-markov-性)和两片切口公式，若 $\Theta$ 为实际空间反射加复共轭，则
$$
 \begin{aligned}
   \langle Y\Omega,\eta_D\rangle
                   &=E_P[G \Psi(Y)\,E_P(b_D\mid\Gamma)],\\
   \langle Y\Theta Y\Theta\Omega,\eta\rangle
                   &=E_P[G|\Psi(Y)|^2] .
 \end{aligned}                                                       \tag{2}
$$
第一行只用 $x$ 方向分开插入和 $D$，第二行把算子及其镜像放在两侧。这里内积对第一槽共轭线性。$G$ 在两行中都只读镜面本身，与实际切口没有共同点。


按 $x$ 镜面作一次反射，[同一配分交比](outside.md#中面以外和中面外部)给
$\|E_P(b_D\mid\Gamma)\|_2^2\le C_c$。由 (2) 及 Cauchy，再如[有界算子在两侧的实现](outside.md#另一个方向上的反射正性)取极限，得到对每个 $Y\in M'$，
$$
       \boxed{\qquad
       |\langle Y\Omega,w_D\rangle|^2
                       \le C_c\,\langle Y JYJ\Omega,w\rangle .
              \qquad}                                              \tag{3}
$$
具体先取紧内有界空间片的算子。实际代表与镜像在所用有限向量表上同时强实现，包括先作用镜像后的真空输出。因而即使 $\eta,\eta_D$ 未必有紧的能量尾，这两个配对也只读其投影。任意楔算子再用有界强星极限。每格距下对实际算子的强星逼近和 $\Gamma$ 的有界柱函数逼近可先在不等式中取完，不须逐格控制任意切口核的上确界。

右侧非负，故 $w\in\mathcal P_M$。令 $s\in M'$ 是 $w$ 的支撑投影，即到 $\overline{Mw}$ 的投影。以 $Y=(1-s)Z,\ Z\in M'$ 代入 (3)。因 $JYJ\in M$ 且 $Y^*w=0$，右侧为零。由 $M'\Omega$ 稠密，$(1-s)w_D=0$，得 (1)。

## 相隔的两个读数

令 $I$ 为 $Q_n\cap\{t\le-cn\}$ 内与 $\rho$ 对称的任意一批删弱，$b_I$ 为归一化密度。写 $q$ 为 $b_I P$，$q^{-D}$ 为再施 $D$ 的真实律。取

$0\le F\le1$，只读 $Q_n\cap\{x\ge0,\, t\le-cn\}$，允许触及 $\Gamma$。$G$ 仍如上。则
$$
 \boxed{\quad
        q(FG)\to0\qquad\Longrightarrow\qquad
          \min\{q(F),P(G)\}\to0,\qquad q^{-D}(FG)\to0 .
                     \quad}                                        \tag{4}
$$
特别地，在任一有正质量的子列上，两个测试各自保留正质量就足以使 $q$ 下的乘积有正质量。并未要求这两个有界测试所读的角数有界。

考虑任一磁聚点的实现及超滤。由[删键局域制备](outside.md#结论)及空间反射正性，
$$
                \xi=[E_P(b_I F\,\rho F\mid\Pi)]\in\mathcal P_M,
 \qquad
             \langle\xi,w\rangle=\lim q(F\,\rho F\,G)=0 .          \tag{5}
$$
这里交换 $t$ 的两侧，$F\,\rho F$ 对 $x$ 反射为模平方。若 $\xi\ne0$，则 $\xi$ 有正热时间留白，即 $\xi=e^{-hH}\xi'$，$h>0$，$\xi'\in\mathcal K_0$。这是将投影面下移 $\lfloor cn/2\rfloor$ 并再用一次上述制备，随后作真实热转移。$\xi$ 对两侧楔都循环。说明这一点，以免将任意非负向量当作忠实向量。


确实，若 $\zeta\perp M\xi$，取紧含该楔的一个小开盒内任意有限个局部算子 $B_j$。对时空平移 $U$，函数
$$
     \big\langle \zeta, U(a_1) B_1\,U(a_2)B_2\cdots
                U(a_k)B_k U(-\textstyle\sum_j a_j)\xi\big\rangle
$$
在各参数足够小时为零，因为累积平移后各局部算子仍在楔内。沿任一固定正时向量把某个 $a_j$ 延拓至上半窄带。由[能量谱锥](../modular/vector.md)及末项的正热隙，条带上有界并连续到实边，无须移动其它实参数。故实开段上的零延至整条实线。让各参数依次沿张满时空的三个正时方向使用此结论，得到所有平移后仍为零。由[开覆盖的可加性](../armmotion/boost.md)及[整平面不可约性](../cofinal/exact.md#切开任意有限条直线)，这些乘积弱生成全部有界算子，$\xi\ne0$ 遂使 $\zeta=0$。负侧相同。

标准形式的自然锥中，两个正交向量在两侧代数的支撑投影分别正交。这里只需较弱的事实。若 $\xi,w$ 都在自然锥且 $\langle\xi,w\rangle=0$，则对 $B\in M$，因
$$
          \langle (1+zB)J(1+zB)J\xi,w\rangle\ge0
                                   \quad(z\in\mathbb C)
$$
的常数项为零，一次项恒为零，故 $\langle B\xi,w\rangle=0$。用 $\xi$ 的循环性，(5) 给 $\xi=0$ 或 $w=0$。若 $w=0$，立即 $P(G)\to0$。若 $\xi=0$，则由 $\rho$ 镜面分隔，

$$
                 q(F)^2\le q(F\,\rho F)
                      \longrightarrow\langle\Omega,\xi\rangle=0 .
$$
这里 $q$ 为局部改动的对称律，给定 $\Gamma$ 后两侧仍条件独立且镜像同律。得 (4) 第一个结论。

若 $w=0$，由 (1) 亦有 $w_D=0$。$[E_P(b_I\mid\Pi)]$ 为物理向量，故 $E_P[b_I G b_D]\to0$。若 $\xi=0$，由 $\rho$ 方向的反射 Cauchy 和 $t$ 方向分隔，
$$
 \begin{aligned}
        E_P[b_I F b_D]^2
            &\le E_P[b_I F\,\rho F\, b_D\,\rho b_D]\\
            &=
         \left\langle E_P(b_I F\,\rho F\mid\Pi),
                            E_P(b_D\,\rho b_D\mid\Pi)\right\rangle
                 \longrightarrow0 .
 \end{aligned}
$$
末项第二个向量二阶有界，因 $D,\rho D$ 分离，配分交比有界，且二者都到 $\Pi$ 有正距离。分母 $E_P[b_I b_D]\ge1$ 由 Ginibre 对不同键的混合对数压强非负，沿较弱图恢复两批键即可。这证明 (4) 第二个结论。若有反例子列，先在其上取磁聚点和超滤，故实际序列也成立。

## 一个正交空间的推论

即使 (5) 的 $\xi$ 没有正热留白，只要它在自然锥内，由上文对 $1+zB$ 的计算及 (1)，
$$
                  \langle \xi,w\rangle=0
                       \quad\Longrightarrow\quad
                     \langle\xi,w_D\rangle=0 .
$$
这只是一侧 $D$ 的结论，没有把 $w_D$ 换成来自 $D,\rho D$ 的双插入。


## 有隙时允许联合测试

在 (4) 的几何中，改取 $G$ 为 $Q_n\cap\{x=0,\,t\ge0\}$ 内的一组真角表。$F$ 为该式允许读取 $F$ 的那一整块真角。对任意 $0\le h(F,G)\le1$，有
$$
        \boxed{\qquad
                   q(h)\to0\quad\Longrightarrow\quad
                           q^{-D}(h)\to0 .
                      \qquad}                                       \tag{6}
$$
读数和图改动都可随 $n$ 变动。联合测试不必拆成有限张矩形，特别可在看过 $G$ 后任选半侧事件。这次要求 $G$ 有固定物理大小上界，并且两组读数在 $t$ 方向有固定正距离。

先对 $G$ 作任意有限分箱，取一箱 $B$。把用于 (2) 的时间零面移至 $t=-\lfloor cn/2\rfloor$，仍叫 $\Pi$，相应提高 $D$ 及 $G$ 的时间坐标。以 $\lambda$ 表 $G$ 在一只固定自由长方体中的参考律。具体可在
$$
         |x|\le cn/8,\quad -cn/8\le t\le 2n,\quad |z|\le 2n
$$
的原时间坐标中放置这个长方体，取整。令 $g=\mathbf1_B/\lambda(B)$，零测箱略去。按固定比例余量的联合删边上盖，在任一箱上有
$$
 \begin{aligned}
   E_P g&\le C_c,\qquad E_P[g b_D\,\rho b_D]\le C_c,\\
   \|E_P[g C\mid\Pi]\|_2&\le C_c
                  \qquad(C=1,\ b_D,\ b_D\,\rho b_D).
 \end{aligned}                                                       \tag{7}
$$

第一行有 $b$ 时先把它们收到图中，配分交比有限，随后切出参考体。第二行反射平方后有两份 $g$，以及至多四批改边。这四批彼此有正余量，到两只参考体也有固定余量。归一化的费用用[分离的配分交比](outside.md#中面以外和中面外部)固定次。再在已改图中同时切出两只自由参考体，[联合删边 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)付常数后，余下的两个积分各为一。

(1)–(3) 允许把 $G$ 的有界测试替换为 $g$。确实向量范数用 (7)，而 (2) 中的 Cauchy 只须
$$
          E_P\big[g\,E_P(b_D\mid\Gamma)^2\big]
                   = E_P[g b_D\,\rho b_D]\le C_c .
$$
故对每份这样的箱列及每列 $0\le f=f(F)\le1$，
$$
               q(fg)\to0\quad\Longrightarrow\quad
                                     q^{-D}(fg)\to0 .               \tag{8}
$$
具体地，$q(f\,\rho f\,g)\le q(fg)$ 仍成立。按 (5) 的证明，$\xi=0$ 或 $w=0$。后者时直接用 $w_D=0$ 控制 $E_P[b_I g b_D]$。前者时在 $x$ 面带 $g$ 作 Cauchy 得
$$
    E_P[b_I f g b_D]^2
       \le E_P[b_I g]\, E_P[b_I f\,\rho f\, g b_D\,\rho b_D].
$$
第一项由 (7) 有界，第二项由 $\xi=0$ 与 (7) 趋零。(7) 也给 $q^{-D}(fg)\le C_c$，可直接在改完两批键后切出参考体。


对每个 $n$，以 $G$ 的有限分箱的测试逼近 $h$，在 $q+q^{-D}$ 下使一阶误差小于 $1/n$ 即可。记各箱上的测试为 $f_B(F)$，则两份期望就是分别以 $\lambda(B)$ 为权的 $q(f_Bg_B),q^{-D}(f_Bg_B)$ 平均。若 (6) 失败，前者的平均趋零，后者有正下界且各项一致有界，于是能选一列箱使 (8) 失败，矛盾。

(6) 的关键限制是空间镜正侧的整处读数与镜面另一段在时间方向正离。若在镜面上补一段连接两处的真角，参考体与其时间镜像就可能相碰，(7) 的第二行尚无此时的统一界。对两侧各读完整半盒，给定整镜面后的两侧分隔不能直接去掉这段余量。
