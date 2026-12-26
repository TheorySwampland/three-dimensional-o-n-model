# 共同标签产生梯度小于任意负幂的壳上预测

**原格条件化约，待复核。** 采用[逐聚点的面角输入](../armmotion/subsequence.md)中的三维自由 XY、$\beta_\chi$ 及任一磁场收敛列和自由超滤。用[原格多段分隔 (1)](../twoleg/ramp.md#结论)。不预设全格距极限或共形性。下文给出若有非平凡共同标签时必须出现的低梯度现象。最后的多项式弱 Poincaré 估计尚未取得。

## 正距的两端

以 $R\asymp n$ 为格点长度，$Q_r$ 为三维格盒。取时间零面 $\Pi$ 中的两块 $G\subset Q_{R/2},\ F\subset Q_{3R}^c$，$Z=\Pi\setminus(F\cup G)$。允许 $F$ 是整个远半面。$Z$ 是有界个数的轴向长方体的并，允许无界。用同一字母表示区域和真角。给定 $[0,1]$ 值的两列函数，
$$
             f_n=f_n(G,Z),\qquad g_n=g_n(F,Z),\qquad
             \lim_{\mathscr U}E|f_n-g_n|^2=0 .                       \tag{1}
$$
若共同读数可模零写成只读 $Z$ 的函数，就有 $\lim_{\mathscr U}E\operatorname{Var}(f_n\mid Z)=0$。反向也成立。这里不必假定读数是标签或磁函数。

记 $X_R$ 为普通磁盒和，$D=Q_{2R}\setminus Q_R$。令 $L$ 为大参数。对每个固定 $K$ 可取若干预定的同心子壳和一套参数 $t$，参数各自在 $[0,1]$ 独立均匀，子壳数及参数个数只依赖 $K$。取报告
$$
     Y_i=\sqrt{v_i(t)}\,s_i+N_i,\qquad
     L\le v_i(t)X_R\le 3L,\qquad i\in D ,
$$
其中 $N_i$ 是独立标准二维高斯。令 $h_t(Z,Y)=E[f_n\mid Z,Y]$，固定参数求期望，不把精度参数列入高斯坐标。则有
$$
 \boxed{\qquad
       \limsup_{\mathscr U}\int
       \left(
         E|h_t-f_n|^2+E\|\nabla_Y h_t\|^2
       \right)dt\le C_K L^{-K}.
             \qquad}                                                \tag{2}
$$
梯度在实际报告的标准噪声坐标上取全部欧氏平方和。若 (1) 给出非平凡的共同标签，记 $\sigma^2=\lim_{\mathscr U}E\operatorname{Var}(f_n\mid Z)>0$，那么
$$
        \lim_{\mathscr U}\int E\operatorname{Var}(h_t\mid Z)\,dt
                      \ge \sigma^2-C_K L^{-K}.                      \tag{3}
$$
即使每点精度可在固定倍数内变化，梯度仍可按平均降到任意预先指定的负幂。这里先选 $K$，再取 $L$ 充分大，最后送格距趋零。

## 两道分隔

将 $D$ 在半径 $3R/2$ 处分为内外两半 $D_1,D_2$。在两半的严格内部各布置一次[原格多段计划](../twoleg/ramp.md#结论)，例如间隙分别取 $[9R/8,11R/8]$ 和 $[13R/8,15R/8]$。其各道子壳记为 $B_j$，变化参数为 $u_j$。各点精度取
$$
       v_i=\frac{L}{X_R}
               \left(1+t_a+\sum_j u_j\mathbf1_{\{i\in B_j\}}\right),
                    \qquad i\in D_a .
$$
两半的 $t_a$ 另行独立。子壳按格点互不相交。下文以 $t$ 统记全部参数，也用 $t_a$ 单独表示对应一半的增量。

对每半的分隔，另一半和额外底表取固定参数，点精度仍在所需上界内。用内半分隔时，$G$ 在内端，$D_2,F$ 都在外端。用外半分隔时，$G,D_1$ 在内端，$F$ 在外端。故
$$
                     \int I(G:F\mid Z,Y)\,dt\le C_K L^{-K}.          \tag{4}
$$
若 $F,Z$ 无界，先截取有限分箱及有限已给记录，再取递增极限。可先对有限两端分箱在条件槽用鞅收敛和 Fatou，最后对两端分箱取上确界，见[两片的穷尽](../hitting/product.md#构造)。

记 $\mathcal J=(Z,Y)$。任给一对 $[0,1]$ 值函数 $f=f(G,Z),g=g(F,Z)$，有
$$
   E\operatorname{Var}(f\mid\mathcal J)
       \le E|f-g|^2+C\sqrt{I(G:F\mid\mathcal J)} .
$$
事实上按给定 $\mathcal J$ 后两端独立的积律算平方差，会给出两项条件方差及均值差的平方。实际平方差同它之差由平均总变差控制。将 (4) 的指数预取为 $2K$，结合 (1)，即得 (2) 第一项。条件方差分解给出 (3)。

## 给定另一道报告后再微分

在 $D_a$ 上将 $t_a$ 所给的精度另作一张独立高斯报告 $Y'_a(t_a)$，其余精度合为 $Y^{(a)}$。两表合并后与原报告有相同后验，因为按精度加权合成以后只余独立纯噪声。令 $\mathcal J_0^{(a)}=(Z,Y^{(a)})$。用外半分隔时，给定 $\mathcal J_0^{(1)}$，额外报告 $Y'_1(1)$ 是内端的私有处理。因此
$$
        \int I(F:Y'_1(1)\mid\mathcal J_0^{(1)})\,dt
                         \le C_K L^{-K}.                           \tag{5}
$$
左侧被积函数不使用 $t_1$。同理由内半分隔得到交换 $F,D_1$ 为 $G,D_2$ 的式子。这里对分隔预先给出的只有 $\mathcal J_0^{(a)}$，尚未把额外报告交给两端。

给定所有底表和 $Z$，在 $0\le t_1\le1$ 增读第一半报告。由[高斯条件信息公式](../transmission/cost.md#结论)或直接对高斯似然求导，
$$
   I(F:Y'_1(1)\mid\mathcal J_0^{(1)})
       =\frac{L}{2X_R}\int_0^1\sum_{i\in D_1}
            E|E[s_i\mid\mathcal J,F]-E[s_i\mid\mathcal J]|^2\,dt_1 .
$$
所以对右端读数 $g_n$，将 $s_i$ 在条件协方差中先投到 $\mathcal J,F$，按 Cauchy 及 (5) 有
$$
     \int\frac{L}{X_R}\sum_{i\in D_1}
              E|\operatorname{Cov}(g_n,s_i\mid\mathcal J)|^2\,dt
                           \le C_K L^{-K}.                         \tag{6}
$$
对左端读数 $f_n$ 也有 $D_2$ 上的同样结论。

将 (6) 中的 $g_n$ 换成 $f_n$ 时不能逐格点直接支付 (1) 的误差。对 $e=f_n-g_n$，给定 $\mathcal J_0^{(1)}$，同一高斯预测鞅的平方变差公式给
$$
     \frac{L}{X_R}\int_0^1 \sum_{i\in D_1}
              E|\operatorname{Cov}(e,s_i\mid\mathcal J)|^2\,dt_1
        = E|E[e\mid\mathcal J]-E[e\mid\mathcal J_0^{(1)}]|^2
                                  \big|_{t_1=1}
        \le E|e|^2 .                                               \tag{7}
$$
具体可把增读报告写成 $t_1\sqrt{L/X_R}\,s_i+B_i(t_1)$，创新布朗运动的系数为 $\sqrt{L/X_R}\operatorname{Cov}(e,s_i\mid\mathcal J)$，由 Itô 等距即得。固定格距下信号有界，报告坐标有限。对 $h_t$ 有
$$
               \nabla_{Y_i}h_t=\sqrt{v_i}\operatorname{Cov}
                                     (f_n,s_i\mid\mathcal J).
$$
合并 (6)、(7) 和 $v_i\le3L/X_R$，则 (1) 在超滤后消去误差，给出 (2) 的第二项。

## 剩余检验

例如若对所有上面计划中的 $[0,1]$ 值光滑读数 $H(Z,Y)$，有
$$
       \int E\operatorname{Var}(H\mid Z)\,dt
             \le C_K L^b \int E\|\nabla_Y H\|^2dt + o(1)            \tag{8}
$$
沿先送超滤、再送 $L$ 的次序成立，$b$ 与 $K$ 无关，读数可依赖参数，则在 (2) 取 $K>b$ 排除非平凡共同标签。只需要对这些特殊的后验预测有 (8)，不一定要对所有光滑读数证明。亦可对任意固定容差 $\eta>0$ 以 $\eta$ 代替 $o(1)$，允许 $b$ 依赖 $\eta$。

尚未证明 (8)。若先条件于壳的全部真角，报告只余独立高斯，普通高斯 Poincaré 能控制的只有这一部分噪声。报告中的真角漂移在给定 $Z$ 后仍有随机性。直接按[低精度终段](../exit/chamber.md#自然尺度盒数)的比较还涉及已给真角穿过壳的问题，即使有固定间隙，该类一般估计的代价也随自然尺度盒数指数增长。
