# 三份磁场的乘积与三次起全部谐波的高斯尾

研究推导，待复核。三维最近邻铁磁 XY，$0<\beta<\beta_c$，零场全格自由态，$z_x=e^{\mathrm i\theta_x}$。下面不要求 $\beta<\beta_\chi$。一、二次谐波在假设的中间温带均有无穷磁化率。这里说明从三次起已有所有实源的二次增压上界，关键是温带内的[五次方估计 (5)](../../../ising-to-o-n/work/xy-threshold/field.md#先积分再选尺度)。

## 结论

对 $j=1,2,3$，在三份独立的零场自由态中分别取一个实单位轴上的自旋分量 $X^j$。任意有限支撑的复系数 $f$，$2\le p<\infty$，均有
$$
     \boxed{\quad
           \left\|\sum_x f_x X^1_xX^2_xX^3_x\right\|_p
                         \le C_\beta\sqrt p\,\|f\|_2 .
       \quad}                                                       \tag{1}
$$
因而对每个固定整数 $q\ge3$，
$$
 \boxed{\begin{aligned}
    \left\|\sum_x f_x z_x^q\right\|_p&\le C_{\beta,q}\sqrt p\,\|f\|_2,\\
    \log\left\langle
        \exp\!\left(\operatorname{Re}\sum_x f_x z_x^q\right)
        \right\rangle&\le C'_{\beta,q}\|f\|_2^2 .
 \end{aligned}}                                                     \tag{2}
$$
(2) 同样适用于任意有限削弱子图的零场自由态。这里只要求各边非负且不超过原来的强度，不用此子图的任何平移或反射对称性。在 $\beta_\chi\le\beta<\beta_c$，将 $f$ 取为大立方盒的指标可知 (2) 对 $q=1,2$ 连 $p=2$ 都不成立，见[二荷盒和发散](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)。未把 (1)、(2) 推至 $\beta_c$。

## 关于单份的两种估计

令 $\mathcal L$ 为正格点 Laplace 算子。实分量 $X$ 对任意有限支撑实源 $h$ 有
$$
 \log\langle e^{\sum h_xX_x}\rangle
      \le C_\beta (h,\mathcal L^{-1}h),\qquad
 \log\langle e^{\sum h_xX_x}\rangle
      \le \sum_x P_\beta(|h_x|),                                   \tag{3}
$$
$P_\beta$ 是齐次正场的体增压。第一式用[遍历态高斯支配 (2)](../../../ising-to-o-n/work/continuity/ergodic.md#一任何平移不变态的高斯支配)。第二式先在二次幂边长的环面应用逐点反射的棋盘比较，再送热力学极限。具体地，对每个位置允许从有限列表选场值，在对数增压中减去各位置齐次体增压之和，体增压先用同一环面的每点值。任一键面反射把此差的上界换成两种镜射填满后的平均。故最大值可在全格同一场值时取得。可先取使沿第一轴连续相同切片数最大的极大表，沿相同切片段端面反射，若该段短于全长就可延长。继而沿第二、三轴做同样操作，已经取得的方向不变性始终保留。常值时差为零。极限使用无磁化温区的共同极限，正负常值场的体压强相同。

存在按二进边长 $r\ge1$ 编号的数 $d_r$，使得
$$
 \sum_r d_r<\infty,\qquad d_r\ge r^{-1/10},\qquad
 \begin{cases}
      P_\beta(t)\le C t^{6/5} & (t\ge0),\\
      P_\beta(t)\le C d_r^{2/5}t^{6/5} &(0\le t\le 1/r).
 \end{cases}                                                        \tag{4}
$$
在 $\beta\ge\beta_\chi$ 取 $\beta<b<\beta_c$，$r=2^j$ 时可取
$d_r=r^{-1/10}+2^{-2k}\sum_{Q_{2^k}}G_b$，$k=\lfloor j/6\rfloor$。由[五次方场界 (5)](../../../ising-to-o-n/work/xy-threshold/field.md#先积分再选尺度)、所引文中的滑动界与 $P_\beta(t)\le tM_\beta(t)$ 即得。$t>1$ 用自旋有界。在 $\beta<\beta_\chi$ 用有限磁化率的 $P_\beta(t)\le C t^2$ 及 $d_r=r^{-1/10}$ 即可。

## 分块仿射投影

在有限大立方体中取对齐的二进分格。每格 $B$ 边长 $r$，令 $P_B$ 为计数测度下到格内仿射函数的正交投影。边长一时恒等。记
$$
                    Z_B=\sqrt r\,\|P_B X\|_\infty .
$$
任取有限组两两不交的格子，边长允许不同。在每个格子指定阈值 $s_B\ge0$，有
$$
 \Pr\{Z_B\ge s_B\ \text{对全部指定格}\}
     \le C^{\#\text{格}}\exp\Big(-c\sum_B\psi_{r(B)}(s_B)\Big),
\qquad
 \psi_r(s)=
 \begin{cases}
    d_r^{-2}s^6,&s\le r^{1/10},\\
    s^6,&s>r^{1/10}.
 \end{cases}                                                       \tag{5}
$$
确实 $P_B$ 有常数和三个居中坐标的正交基，取每格平均平方为一的归一，基函数一致有界。$Z_B\ge s$ 时必有一个有符号的基系数至少 $cs/\sqrt r$。用 (3) 第二式逐格按相应的有符号基函数加场，幅度取小常数乘 $r^{-5/2}s^5$，当 $s\le r^{1/10}$ 再乘 $d_r^{-2}$。后一情形中每点场强至多 $r^{-1}$，因为 $d_r^{-2}\le r^{1/5}$。代入 (4)，用指数 Markov 并对基函数及符号取并即可。

这里需要 (5) 的两个后果。对同一边长 $r$ 及非负格权 $w_B$，有
$$
      \left\|\sum_B w_B Z_B^4\right\|_p
           \le C d_r^{4/3}\big(\sum_B w_B+p\max_B w_B\big).
                                                                      \tag{6}
$$
对不交且允许边长不同的一组格子，有
$$
        \left\|\sum_B Z_B^6\right\|_p
                \le C\big(\sum_B d_{r(B)}+p\big).                    \tag{7}
$$
为证 (6)，注意 $\psi_r(s)\ge c d_r^{-4/3}s^4-C$。在小值区用 $a^6\ge a^4-1$，在大值区用 $s^2\ge r^{1/5}\ge d_r^{-4/3}$。因而任一格子子集 $I$ 上的联合尾至多为 $C_1^{|I|} e^{-c\sum_{I} y_B}$，其中要求 $d_r^{-4/3}Z_B^4>y_B$。先设 $\max w_B=1$。将各格的指数写成
$$
       1+\int_0^\infty t w_B e^{tw_By}
                        \mathbf1_{\{d_r^{-4/3}Z_B^4>y\}}\,dy .
$$
展开乘积，取固定小 $t>0$，期望至多 $\prod_B(1+C t w_B)$。尾积分及缩放给 (6)。对 (7) 令 $y_B\ge d_r$，则 $s\ge y_B^{1/6}$ 时 $\psi_r(s)\ge c(y_B+1/d_r)$，常数允许依赖 $\sup d_r$。大值区用 $s^6>r^{3/5}\ge 1/d_r$。故对 $(Z_B^6-d_r)_+$ 作相同的指数展开，所得界为 $\prod_B(1+C e^{-c/d_r})$。再用 $e^{-c/d_r}\lesssim d_r$ 即得 (7)。

## 一阶和零阶矩的消失

在格子全层写 $P_r=\oplus_B P_B$，置 $D_r=P_r-P_{2r}$。可只在指定的一些完整父格上保留 $D_r$，其余置零。对任意实表 $f_r$，有
$$
 \Big(\sum_r D_r f_r,\mathcal L^{-1}\sum_r D_r f_r\Big)
                 \le C\sum_r r^2\|f_r\|_2^2 .                        \tag{8}
$$
这里所有表向全格延零。按对偶，只需对有限支撑的 $u$ 证明
$\sum_r r^{-2}\|D_r u\|_2^2\le C(u,\mathcal L u)$。每个完整父格上减去一个仿射函数，先使三个向前差分在各自内部边上的均值为零，再使函数均值为零。对函数和三个差分各用一次矩形盒的离散 Poincaré，得
$$
              \|D_r u\|_2\le C r^2\|\mathcal L u\|_2 .
$$
确实内部二阶差分的平方和不超过全格的平方和，而后者按 Fourier 乘子就是 $\|\mathcal L u\|_2^2$。另有 $\|D_r u\|_2\le\|u\|_2$。把 $u$ 按 $\sqrt{\mathcal L}$ 的频率分为互不交的二进片 $u_l$，每片频率约为 $l^{-1}$，这里 $l$ 也允许小于一。于是
$$
        r^{-1}\|D_r u\|_2
          \le C\sum_l \min(r/l,l/r)\,l^{-1}\|u_l\|_2 .
$$
二进层上可和卷积得所需对偶式。采用仿射投影是为了保留 $r/l$ 的小尺度因子。

## 三份独立场

证明 (1)，取 $\|f\|_2=1$，只写实权。将支撑放入一个大二进立方格，记 $\omega(B)=\sum_{x\in B} f_x^2$。把 $\omega(B)>1/p$ 的格逐次平分到八个子格，遇到单位格即停。仍大于 $1/p$ 的终端都是单位格，至多 $p$ 个，其贡献确定地至多 $\sqrt p$。其余终端每格权至多 $1/p$，每个边长至多 $8p$ 个，它们两两不交。

在每个后类终端 $B$ 内，把逐点乘积在各层望远镜求和。先计最粗层的
$\sum_B\sum_{x\in B}f_x\prod_{j=1}^3 (P_B X^j)_x$。绝对值至多
$$
 \sum_B\sqrt{\omega(B)}\prod_{j=1}^3 Z_B^j
       \le\prod_{j=1}^3\left(\sum_B (Z_B^j)^6\right)^{1/6},
$$
$Z_B^j$ 的上标是副本号。由 (7)、$\sum_B d_{r(B)}\le 8p\sum_r d_r$，此项 $p$ 阶范数至多 $C\sqrt p$。

对其余层，用三次替换写
$\prod_j P_r X^j-\prod_j P_{2r} X^j$，每项有一份是 $D_r X^j$，另两份各为 $P_r$ 或 $P_{2r}$ 的投影。以第一份为差时的全部层为例，令 $D_r$ 只保留在某个后类终端内的完整父格。给定其余两份，用 (3) 第一式及 (8)，对第一份取 $p$ 阶范数，至多为
$$
 C\sqrt p\,\bigg(\sum_r r^2\sum_{x\in E_r} f_x^2
                   |P_{s_2}X^2(x)|^2 |P_{s_3}X^3(x)|^2\bigg)^{1/2}.
$$
这里 $E_r$ 为保留的父格之并，$s_2,s_3\in\{r,2r\}$。括号内部每层由 $2a^2b^2\le a^4+b^4$ 界成两个格权和的常数倍，
$$
            \sum_{B\subset E_r:\ r(B)=s_j}
                            \omega(B)(Z_B^j)^4 .
$$
各格权都至多 $1/p$，权和不超过一，由 (6)，该层的 $p/2$ 阶范数至多 $C d_{s_j}^{4/3}$。层和一致有界。另两次替换完全同样，证得 (1)。

## 从乘积到谐波

记 $c(A)=\langle z^A\rangle$。对任意固定整数 $q\ge3$ 和任一整数表 $A$ 有
$$
             0\le c(qA)\le C_q^{\|A\|_1} c(A)^q .                   \tag{9}
$$
只须在有限图证明。用[双角定向计数](../../../ising-to-o-n/work/switch/identity.md#定向数)，固定全部无向次数，每张边的副本带标号，$N_A$ 表示散度为 $A$ 的定向数。对任一 $l\ge2$，
$$
                   N_{lA}\le 2^{l\|A\|_1} N_{(l-2)A}.
$$
确实给每点放 $l|A_x|$ 条同号外腿，各点任选入出半边的完全配对。开迹给一张二部多重图，正端和负端每点的度都是 $l$ 的倍数。在端点将每 $l$ 根腿分成一组，这张图就成为 $l$ 正则二部图。由 Hall 定理取完美匹配，反向匹配所选的开迹及相应外腿。各点半边配对原样留下，散度变为 $(l-2)A$。固定选择规则后，知道哪些外腿反了即可逆向，外腿选择数至多为上式所付的因子。各点配对阶乘只依赖总度，故可以约去。双角读数遂给
$$
      c(lA)=[N_{lA}^2]\le 2^{l\|A\|_1}[N_{lA}N_{(l-2)A}]
                       =2^{l\|A\|_1}c((l-1)A)c(A).
$$
迭代即得 (9)。偶数倍也可直接用[二倍荷比较](tilt.md#易轴与双层的压强不等式)。

将 $\big|\sum f_x z_x^q\big|^{2n}$ 展开，系数取绝对值，有限削弱图的每个电荷矩都可先由 Ginibre 放大到原全格。再用 (9) 和 $0\le c(A)\le1$，得到
$$
 \left\langle\Big|\sum f_x z_x^q\Big|^{2n}\right\rangle
      \le C_q^{2n}\mathbb E
         \Big|\sum |f_x| z_x^{(1)} z_x^{(2)} z_x^{(3)}\Big|^{2n}.
$$
右边用 (1) 及实虚部展开，再把 $p$ 向上取到偶数，得 (2) 的矩界。实部关于零对称，偶矩代入指数级数给另一式。

## 小权窗极限

若 $\sup_n\|f_n\|_2<\infty$，$\|f_n\|_\infty\to0$，且
$$
          \left\langle\Big|\sum_x f_n(x) z_x^q\Big|^2\right\rangle
                                             \longrightarrow v,
$$
则 $\sum f_n(x) z_x^q$ 在全格自由态下趋于圆对称复高斯，方差 $v$。所有固定阶矩和实线性指数矩同时收敛。允许 $v=0$。

确实由[内壳和](../../../ising-to-o-n/work/os/temperature.md#结论)及 $G(x)\lesssim (1+|x|)^{-1}$，$\sum G^q<\infty$。对固定 $j$ 对正负端，由 (9) 和[普通配对上界](../../../ising-to-o-n/work/loop/overlap.md)有
$$
 c\Big(q\sum_{i=1}^j(x_i-y_i)\Big)
        \le C_{q,j}\sum_{\pi}\prod_{i=1}^j G(x_i-y_{\pi(i)})^q .
$$
在矩展开中凡不能按某种配对把各对间距限在 $L$ 内的项，绝对总量至多 $C'_{q,j}\sum_{|x|>L}G(x)^q$，用每对的 $\ell^2$ 权及卷积。对独立 Wick 配对和也是同一个估计。固定 $L$，已经按距离至多 $L$ 配成对后，若有两对相距不超过固定的 $M>2L$，总贡献为 $O_{q,j,L,M}(\|f_n\|_\infty^2)$，因为这两对中可把其中一对的两个标签都放到上确界，其余用 $\ell^2$。剩余配置只有一个这样的近距离配对。每对为有限种中性模板，用[分离聚簇](../../../ising-to-o-n/work/continuity/prediction.md#结论)，所有这些模板的共同期望与各自期望乘积之差随 $M\to\infty$ 一致趋零。亦可用全格唯一 Gibbs 态的平凡尾逐次剥离一个局部模板。其余 Wick 配对都含远距离项。先令 $n\to\infty$ 再令 $M,L$ 依次趋无穷即得该矩的极限 $j!v^j$。不平衡矩恒零，最后用 (2) 给一致可积性。

## 同轴正扰动

在原模型加 $t\cos(q\theta)$，$t>0$，记最大纵向的一、二次谐波均值为 $m_1(t),m_2(t)$，分别用 $\cos\theta$ 和 $\cos2\theta$ 的齐次场压强右导数定义。对每个固定 $q\ge3$，
$$
                m_1(t)=o(t^{1/3}),\qquad
                m_2(t)=o(t^{2/3})\qquad(t\downarrow0).             \tag{10}
$$
确实在大自由盒用 Cauchy 将含 $t$ 和探测场 $h$ 的配分比上估为两种单独扰动加倍后配分比的平方根之积，去掉单独 $t$ 的增压只有利于上界。取体极限，对探测场用凸性。于是
$$
      m_l(t)\le [C_{\beta,q} t^2+\tfrac12 P_l(2h)]/h ,
$$
其中 $P_l$ 为原模型单加第 $l$ 次谐波的增压。由 (4) 和[易轴增压上界](tilt.md#结论)，分别有 $P_1(h)=o(h^{6/5})$，$P_2(h)=o(h^{3/2})$。第二条在 $\beta_\chi\le\beta<\beta_c$ 可将温度参数先增到开区间内。在 $\beta<\beta_\chi$，由 $c(2A)\le c(A)$ 及普通场的有限磁化率直接有 $P_2(h)\le P_1(h)\lesssim h^2$。取 $h=A t^{5/3}$ 或 $A t^{4/3}$，固定 $A$ 先送 $t\downarrow0$ 再送 $A\to\infty$ 得 (10)。均值非负由 Ginibre。特别在 $q=4$ 情形，对称地增强 $|\cos 2\theta|$ 后若有二次谐波自发均值，必须满足 (10)。尚未证明这种增强能强制二次谐波有序，也没有在此用复合谐波的发散磁化率推出 Ising 型的场下界。
