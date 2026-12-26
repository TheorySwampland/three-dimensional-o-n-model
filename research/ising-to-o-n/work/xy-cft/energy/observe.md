# 嵌套读数的一份正测量

**研究推导，待复核。** 取[独立小平移](order.md)的物理空间 $\mathcal H$、层数 $m$、$G$、$n_i$、$\mathcal G$ 及 $\mathcal U_i(a)$。总平移三分量仅在最高能量改为有界。$P_{\lambda R}$ 是固定原始小带，$p=\mathcal P_R$。以下构造一份正算子值概率测度，保留单侧全部负部及另一侧带先前读数权的一阶下界。

## 结论

记 $x=(x_1,\ldots,x_m)\in\mathbb R^m,\ h=(h_0,h_1,h_2)\in\mathbb R^3$，并写
$$
             (D h)_i =n_i\cdot h,\qquad y_i=n_i\cdot h-x_i.
$$
有同一正算子值概率测度 $\mu(dx,dh)$，令 $M(f)=\int f(x,h)\,d\mu$，则
$$
 \begin{gathered}
            M(h)=G,\qquad
            \|M(|x|^2+|h|^2)\|\le C R^2,\\
 \boxed{\quad
       P_{\lambda R}M((x_i)_-)P_{\lambda R}\le C P_{\lambda R},
       \qquad
       P_{\lambda R}M(f\,y_i)P_{\lambda R}
                                  \ge -C p\,P_{\lambda R}.
                         \quad}                                    \tag{1}
 \end{gathered}
$$
第二式中的 $f$ 是任意取值在 $[0,1]$ 的 Borel 函数，只用 $x_1,\ldots,x_{i-1}$。常数与 $f$ 无关。

$M(x_i),M(y_i)$ 分别有内侧和外侧的真实自伴代表，范数 $O(R)$，至[输入精度 $\doteq$](order.md#数据与记号)。若实线性 $Z:\mathbb R^m\to\mathbb R^l$ 满足 $ZD=0$，则对任何固定 Lipschitz 实函数 $b$，$M(b(Zx))$ 另有一份自伴算子 $B$，满足
$$
       \|B-M(b(Zx))\|\le C_b ,
$$
并且 $B$ 的内、外两侧都有至 $\doteq$ 精度的真实自伴代表，范数至多 $C_b R^{C_b}$。同一 $B$ 使两个代表在低带的作用相差伸缩指数小。内侧始终支在 $W$ 的同一严格内矩形，外侧支在包住 $U$ 且有余量的矩形之外。

## Fourier 读数

取实光滑函数 $g(q)=\prod_j g_j(q_j),\ \varphi(u)=\prod_i\varphi_i(u_i)$，各因子二阶范数为一，支在[换序公式 (2)](order.md#位置的补偿)允许的小盒内。用下式作等距
$$
   (J\psi)(x)=(2\pi)^{-m/2}
         \int e^{-iu\cdot x}\varphi(u)\,\mathcal U(u)J_g\psi\,du .
$$
这是因为 $\mathcal U(u)$ 幺正，$J_g\psi=g\otimes\psi$ 等距。读 $x$ 的乘法及对值域作用的 $\mathcal G$ 的联合谱测度，再以 $J$ 压缩，得到 $\mu$。因 $\mathcal G$ 与各 $\mathcal U_i$ 强交换，且 $g$ 实，$\mathcal G$ 的一阶矩即 $G$。

$\mathcal G$ 作用于 $J_g$ 的范数为 $O(R)$，因为 $G$ 有该界，$g$ 的导数有固定二阶范数。以 $-i\partial_{u_i}$ 作用于 Fourier 积分前的函数，也有 $O(R)$ 的二阶范数界。确实，指数中物理算子范数为 $O(R)$，$q$ 的平移产生 $g$ 的导数；若先将各层改成任意次序，还可打到右侧各因子的 $q$ 依赖，这些导数是与 $G$ 的一次交换，同样为 $O(R)$。故有二阶矩界，对任何次序一致。

把 $\mathcal U(u)$ 中各因子按任意指定次序重排，得到的 $J'$ 在 $P_{\lambda R}$ 输入上与 $J$ 相差至多 $C e^{-cR^\zeta}$，由[相邻换序](order.md#位置的补偿)和 Plancherel 定理即得。对绝对值至多 $1+|x|+|h|$ 的任意实际读数，这一代换在两端低带的误差仍为伸缩指数小，直接用二阶矩及 Cauchy 不等式。由于在任意小的固定原始带上，$J,J'$ 从更小固定带的输入只有伸缩指数小的输出尾，同一代换也可只限输入。说明这一点时，对 $J^*$ 的作用不能只用低带内的伴随。

具体地，令 $P$ 仍表示物理能量投影，延拓到附加空间上。对任意给定的足够小固定 $a>0$，取 $b>0$ 足够小，有
$$
     \|(1-P_{aR})J P_{bR}\|+
                       \|(1-P_{aR})J^*P_{bR}\|\le C e^{-cR^\zeta}.
$$
前者把 Fourier 变换撤去，用各因子的一侧能量尾；后者先对任意输入作逆 Fourier 变换，再用 $\mathcal U(u)^*$ 的同类尾和 $\varphi$ 的二阶范数。对任意次序都成立。物理能量投影与 $x,\mathcal G$ 强交换。对至多一次增长的读数乘 $J$，上述尾仍有效，因为 $J$ 的四阶矩至多 $C R^4$，这从同样的求导再做一次和 $G$ 有界即得；再用 Cauchy 不等式。因此每个 $M$ 读数及重排版本也有相同的带外输入估计，给出只限输入的重排误差。

## 当前层的两种读法

按[独立坐标](order.md#位置的补偿)，$\mathcal U_i$ 的生成元为
$$
      X_i=\alpha_{q_i}(T_i)+\sum_{j<i}n_i\cdot D_j,\qquad
                          D_j=i\nabla_{q_j}.
$$
把第 $i$ 层放在最右。其余 Fourier 变量用 Plancherel 积掉，所以 $x_i$ 的边缘是 $X_i$ 在 $J_g$ 上的谱分布与 $|\widehat\varphi_i|^2$ 的卷积，采用酉 Fourier 约定。这个卷积核一阶矩为零，绝对一阶矩有界。

$X_i$ 的两项强交换，第一项非负，第二项在 $J_g$ 输入上有统一有界的二阶矩。故得到 $x_i$ 负部的上界。且
$$
      M(x_i)\doteq \int |g_i(q_i)|^2\alpha_{q_i}(T_i)\,dq_i .
$$
对 $M(y_i)$ 右端换成相同平均下的 $S_i-bp I$ 即可，使用 $G_i-T_i\doteq S_i-bpI$。由[平移后的真实代表](order.md#两侧的短时代表)得到两者的本侧实现。

要在 $y_i$ 上加先前各读数的权，改把第 $i$ 层放在较早各层的左边，所有较晚层又放在它的左边。积去所有较晚的 Fourier 变量，利用 $\mathcal G$ 与各因子强交换。将较早各层的 Fourier 等距记为 $J_{<i}$，从 $J_g$ 开始。则
$$
       M(f\,y_i)\doteq
           J_{<i}^* f\, (n_i\cdot\mathcal G-X_i) J_{<i},
$$
因为 $-i\partial_{u_i}$ 的矩积分只留下 $X_i$，$\varphi_i$ 实且紧支。这里首先可直接取 $f=f(x_{<i})$。在右端有
$$
           n_i\cdot\mathcal G-X_i
                 =\alpha_{q_i}(G_i-T_i)+\sum_{j\ge i}n_i\cdot D_j .
$$

所有较早的因子都不依赖 $q_j,\ j\ge i$，也不平移这些坐标。因此末项均值为零。第一项在小原始带上不低于 $-bp$ 加伸缩指数小误差，带外范数 $O(R)$，而 $J_{<i}$ 保留所需的输出尾。这就证明 (1)。甚至可允许 $f=f(x_{<i},h)$。确实 $f(x_{<i},\mathcal G)$ 还与每个 $D_j$、物理能量投影、$\alpha_{q_i}(G_i-T_i)$ 强交换。末项均值虽不必为零，但其绝对值至多是各 $n_i\cdot D_j$ 在所用固定 $g_j$ 上的范数之和。

## 消去总平移的读数

对 $Z D=0$ 的固定线性映射，取 $u=Z^* v$，则 $\sum_i u_i n_i=0$。由等距的定义，
$$
   M(e^{iv\cdot Zx})
      =\int\varphi(w)\varphi(w+u)
             J_g^*\mathcal U(w)^*\mathcal U(w+u)J_g\,dw .
$$
只要系数不为零，$u$ 就在[小段乘法 (2)](order.md#位置的补偿)范围。因此
$$
          M(e^{iv\cdot Zx})\doteq
              \left(\int\varphi(w)\varphi(w+u)\,dw\right)
                                      J_g^*\mathcal U(u)J_g .        \tag{2}
$$
按[零总位移](order.md#零总位移)，右端在内外两边各有一套范数至多一的真实代表。误差与 $v$ 无关，因为只用 $u$ 的有界小段。取相反的 $v$，伴随代表也可同时逼近。

对 $b$ 先用固定紧支光滑概率密度卷积，再乘 $R^3$ 球上为一、$2R^3$ 球外为零的光滑截止，得 $b_R$。卷积的误差一致有界，另一误差的绝对值至多 $C_b(1+|Zx|^2)/R^3$。所以 $B=M(b_R(Zx))$ 满足所需范数误差。由有限阶导数的积分上界，$\|\check b_R\|_1$ 至多为 $R$ 的固定幂。按 (2) 积分得到两边的格点代表，伴随同样精度，故可取自伴部。此处先对读数本身作一次固定精度的逼近，再对同一逼近取两个高精度实现。
