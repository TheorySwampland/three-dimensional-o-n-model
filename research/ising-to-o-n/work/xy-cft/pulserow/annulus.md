# 有限正壁的稀有性同时出现在外环

**原格推导，待复核。** 沿用[双筒的四份时间](double.md)、[腰部的正核](../mask/waist.md)和[正墙远移](../mask/outer.md)。三维最近邻临界自由 XY，不要求 W。对充分大的任意固定外半宽，还必须在方环截面出现稀有集合。本页没有把正外墙引入时的改动伸至内壁附近。

## 记号与结论

按[双筒](double.md#几何和结论)的格步，$Y$ 是半宽 $n$ 的开方片，$W$ 为其侧边，$[-s,s]\times W$ 有正硬钉，$s/n\to\epsilon>0$。$U$ 为 $W$ 和半宽 $\lfloor Rn\rfloor$ 外正墙之间的开方环。沿 $x$ 取无限高外正墙，只在上述中段有内墙。$p^R$ 表此时的概率；无外正墙的律记作 $p$。下标 $D$ 或 $D,\rho D$ 表再施正向紧批删弱或同时施与其负向镜像，$D$ 的位置和间隙如上引，$\rho$ 反射 $x$。$A_n$ 是[正核腰部测试](../mask/waist.md#结论)。假设
$$
          E_{p^R} Z(A_n)\to0,\qquad
                   \liminf_n E_{p_D^R} Z(A_n)\ge b>0 .            \tag{1}
$$
只须对所有充分大固定 $R$ 成立，$b$ 与 $R$ 无关。若有额外物理荷，(1) 正由[再钉远正墙 (3)](../mask/outer.md#保留正异常)给出。

记 $\Omega_Y,\Omega_U$ 为内筒和环筒的正单位首向量，两者都按各自截面未钉角的 Haar 概率表示。在环筒中内外正壁沿时间一直存在。则存在 $c>0,R_*<\infty$，对每个固定 $R\ge R_*$，可以在 $x=0$ 的 $U$ 内找到事件 $L_{n,R}$ 使
$$
      \boxed{\qquad
           \int_{L_{n,R}}\Omega_U^2\longrightarrow0,\qquad
               \liminf_n p^R(L_{n,R})\ge c .
           \qquad}                                                 \tag{2}
$$
常数 $c$ 与 $R$ 无关，允许事件依赖 $R$。上引[内片](double.md#从两处删弱返回只钉有限正壁的角表)中相应的集合可以同时保留。以下用格距列极限记号，可在同一给定的自由超滤上使用。

## 两只首投影可以保留在同一个估计中

以下 $B,B_D$ 取[双筒的端向量 (5)](double.md#两侧各自保留两个时间参数)，即固定外正墙而仍以未钉内壁段的相应单批划定 $D$ 的归一化。$y,z$ 分别表 $Y,U$ 角表。记
$$
        w(y)^2=\int B(y,z)^2\,dz,\quad w_D(y)^2=\int B_D(y,z)^2\,dz,
        \qquad u(y)=\int B(y,z)\Omega_U(z)\,dz .
$$
所有积分用相应 Haar 概率。由[首投影 (11)](double.md#另一面有限正墙)，$B$ 与 $\Omega_Y\otimes\Omega_U$ 的内积对固定 $R$ 有正下界，不要求对 $R$ 一致。于是
$$
 \boxed{\begin{aligned}
      \langle u+\Omega_Y,A_n(u+\Omega_Y)\rangle&\longrightarrow0,\\
                \liminf_n\langle w_D,A_n w\rangle&\ge b_1>0 .
 \end{aligned}}                                                    \tag{3}
$$
第一式用[独立四个时间 (7)](double.md#两侧各自保留两个时间参数)。两端均将外时间伸到无穷，分别得到 $u\otimes\Omega_U$。任一端或两端再将内时间伸到无穷，输入就换成 $\Omega_Y\otimes\Omega_U$ 乘前述正内积。各固定时间先取格距极限，谱隙使余项随后趋零，故四项全都趋零。第二式同[切口的 Cauchy 比较](double.md#从两处删弱返回只钉有限正壁的角表)，由 (1) 得到，因 $D$ 和中间钉段互离，内积归一化的下界不依赖于远正墙。并有 $\|w\|=1,\ \|w_D\|\le C$，同样不依赖 $R$。

取 $M_n\uparrow\infty$ 充分慢，使第一式乘以 $M_n^2$ 仍趋零，可依赖 $R$。取
$$
        G=G_{n,R}
          =\{\max(w,w_D)>M_n(u+\Omega_Y)\}.
$$
则
$$
          \|\mathbf1_G(u+\Omega_Y)\|_2\longrightarrow0,\qquad
          \liminf_n\left(\int_G w^2+\int_G w_D^2\right)\ge b_2>0,   \tag{4}
$$
$b_2$ 与 $R$ 无关。确实把两个输入同时截到 $G^c$ 后，配对趋零，失去的部分由算子范数用 $\|\mathbf1_Gw_D\|+C\|\mathbf1_Gw\|$ 上盖。

## 只对内方片使用一次远墙估计

有 $R_*<\infty,\ b_3>0$ 使
$$
               \liminf_n \int_G w^2\ge b_3
                           \qquad(R\ge R_*).                       \tag{5}
$$
事实上 $\int_G w^2=p^R(G)$，$\int_G w_D^2$ 为 $p^R_{D,\rho D}(G)$ 乘有界的分离配分比。由[补远墙 (2)](../mask/outer.md#有界测试的费用)，两概率分别与 $p(G), p_{D,\rho D}(G)$ 相差 $O(R^{-\gamma})$。在没有外墙的图上，由[两处删弱的镜面比较 (9)](double.md#从两处删弱返回只钉有限正壁的角表)，对任意 $d>0$ 存在 $\eta>0$，使 $p_{D,\rho D}(G)\ge d$ 时 $p(G)\ge\eta$，只要 $n$ 充分大。这是对全部 $G$ 的断言，否则选一列反例即矛盾。在 (4) 中先按 $b_2$ 和配分比上界取足够小的 $d$，再取 $R_*$ 大使远墙误差小于 $d/2$ 和 $\eta/2$，即得 (5)。这里补墙估计只用到内侧真角 $Y$，尚未读取随 $R$ 增大的方环。

## 从条件亲和度取出环上事件

取 $m=\lfloor s/2\rfloor$，写 $B=(T_Y^m\otimes1)B_0$。$B_0$ 只比 $B$ 少 $m$ 步内转移，由[归一化 (4)–(5)](double.md#墙的长度)有 $\|B_0\|\le C_\epsilon$，独立于 $R$。写 $b_0(z)^2=\int B_0(y,z)^2\,dy$。由 Cauchy 和[热回返 (2)](../mask/pillar.md#在正侧壁下取热对角)，
$$
        B(y,z)\le a(y)b_0(z),\qquad
        a(y)=\sqrt{T_Y^{2m}(y,y)},\qquad
                      \int a^2\le C_\epsilon .
$$
取 $L=L_{n,R}=\{z:b_0(z)>M_n^{1/2}\Omega_U(z)\}$，则 $\int_L\Omega_U^2\le C_\epsilon/M_n$，且
$$
       \int_{G\times L^c} B^2
          \le M_n^{1/2}\int_G a(y)u(y)\,dy
          \le C_\epsilon M_n^{-1/2}.
$$
最后一步用 (4) 中第一项的直接上界 $C/M_n$。与 (5) 合并即得更强的
$$
  \boxed{\qquad
     \int_G\Omega_Y^2+\int_L\Omega_U^2\to0,\quad
     p^R(G,L^c)\to0,\quad
                     \liminf_n p^R(G,L)\ge b_3 .
           \qquad}                                                 \tag{6}
$$
两份稀有集合在同一次实际取样中同时出现。没有从 $p^R(G,L^c)\to0$ 推出 $p^R(G^c,L)\to0$。同一证明允许两端带[向内折回的正圈](double.md#端部向内折回的一圈)。本页在取外首投影时使用了固定 $R$ 的谱隙，不能将 (6) 直接用在两侧距离仅 $o(n)$ 的一个薄环上。
