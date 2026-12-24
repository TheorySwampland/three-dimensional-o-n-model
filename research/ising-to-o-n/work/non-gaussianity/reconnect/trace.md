# 固定根、至多一条远臂时的余图磁核强收敛

**研究推导，待复核。** 用[零方差方向](degree.md)的 W、三维偶周期磁化率端点 $\beta_*$ 和 $3\le N<\infty$。在该文 (1) 取 $1<\rho<3/2$，即内尺度 $L$ 另满足可积二荷纪录的向内比较。$L,R$ 仍为 $p$ 时间纪录，$R/L\to\infty$，不限制 $Rg_R/(Lg_L)$，不要求牛顿核。记 $A_L$ 为该文 (3) 的未归一平均核。

## 结论

固定 $m\ge1$，当 $k=0,1$，即 $m$ 条同根臂中至多一条到远窗时，对任意固定有界盒 $D$，
$$
          \boxed{\qquad
             \|A_L-C_mG\|_{L^2(D\times D)}\longrightarrow0 .
                 \qquad}                                           \tag{1}
$$
由[算子范数收敛](degree.md#从弱零窗到算子范数)只需证明核在二阶范数的紧性。若 $C_m=0$，其实任意 $k$ 都可直接得到 (1)，因为核逐项非负、总积分趋零，并且由[逐项界 (6)](degree.md#从弱零窗到算子范数)和 $2\rho<3$ 得到平方一致可积。以下假定 $C_m>0$，故 $C_j>0$ 对 $0\le j\le m$ 由同号 Rayleigh 成立，$C_0=1$。

以 $g=g_L$，$O=\delta_o/\sqrt g$，$W=\sqrt g\,w$，$U=\sqrt g\,u$。令 $b_1,\ldots,b_m$ 取值 $W,U$，其中至多一个 $W$。使用 $z=X+\mathrm i Z$ 和一枚与此平面垂直的实色 $Y$，均为实际自旋。置
$$
           S=z_O^m\prod_{\ell=1}^m \bar z_{b_\ell},\qquad
           I_i=\delta_i/\sqrt g,\qquad
           E=\sum_i \nu e_i I_i,\qquad \nu=L^{-3}.
$$
$e$ 为支在定标有界盒内的任意实格盒表。以下可先删掉原点的小邻域，用 (6) 在最后恢复。积分核按格盒常值延拓，二次型在两下标各带 $\nu$，令 $\|\cdot\|_1$ 表算子迹范数，$\|\cdot\|_2$ 表 Hilbert–Schmidt 范数。

## 只用非负的固定正荷源

对非负位置窗 $p$ 记
$$
     q_p(a)^2= 2G_{\rm lat}(p,a)^2
                      -\tfrac12\langle z_p^2\bar z_a^2\rangle .
$$
它是任意实窗 $a$ 上的非负二次型，且对每个固定 $n$，
$$
    \left|\left\langle z_p^n\prod_{j=1}^n\bar z_{a_j}\right\rangle\right|
                 \le C_n\prod_{j=1}^n q_p(a_j).                     \tag{2}
$$
确实对 $F(a)=\langle e^{z_p+\bar z_a}\rangle$，有 $F(0)=1$，零点的一阶导数为 $G_{\rm lat}(p,a)$，负对数二阶导数为 $q_p(a)^2-G_{\rm lat}(p,a)^2$。后者半正定，由[一访矩阵](../traceaxis/active.md#一访的矩阵)的同一证明，固定正源可用任意非负窗。为证高阶，在[同号齐次稳定逼近](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)中把固定正源取倒数，令其余变量从正点沿任意实方向变化。沿线只有实根，故对数 $n$ 阶导数的模在 $n\ge2$ 时至多为 $(n-1)!$ 乘负对数二阶导数的 $n/2$ 次幂，按根倒数的幂和即得。取逼近极限再到边界点，按对数导数的乘积公式得到普通导数的对角估计。多线性极化并先将各方向按 $q_p$ 归一，即得 (2)。零范数方向可先加正定正则化到上界再送零。此处 $a_j$ 可带号，**没有对固定正源 $p$ 使用有号窗**。

## 平面上两种读法

先看一正一负的两枚测试标签，
$$
       P_{ij}=\langle S z_{I_i}\bar z_{I_j}\rangle,\qquad
       P(e)=\langle S z_E\bar z_E\rangle .
$$
对任何二阶有界且格盒延拓弱趋零的 $e$，有
$$
                      \sup_i\left|\sum_j\nu P_{ij}e_j\right|\to0 .  \tag{3}
$$
这里 $i$ 和 $e$ 的支撑都在删掉根邻域的盒内。为证取 $p=O+t I_i$，$t=0,1,\ldots,m+1$。则 $q_p(b_\ell)\le\sqrt2\,G_{\rm lat}(p,b_\ell)\lesssim1$。还要核对 $q_p(E)\to0$。沿 $i/L\to x\ne0$ 的任意子列，
$$
      G_{\rm lat}(p,I_j),\quad
                \langle z_p^2\bar z_{I_j}\bar z_{I_h}\rangle
$$
分别在单变量及双变量的二阶范数有强收敛子列。前者用分离核及向内幂界，后者展开 $p$，正腿重合时用[磁链 (2)](../tensor/apply.md#结论)，不重合时用 W 的[普通磁点分离](../arrival/point.md#磁窗与点槽的共同极限)。为去掉窄带，后者由同号 Rayleigh 逐点至多为 $2G_{\rm lat}(p,I_j)G_{\rm lat}(p,I_h)$，前者由 $0,x$ 附近的 $\rho$ 次幂控制，平方一致可积。于是 $q_p(E)\to0$，因 $e\otimes e$ 亦弱趋零。对 $\langle z_p^{m+1}\bar z_E\prod_\ell\bar z_{b_\ell}\rangle$ 用 (2)，插值取 $t$ 一次项，得到 (3)。

再看同号的两枚测试，
$$
       S_\ell(e)=\left\langle
          z_O^m z_{b_\ell}\bar z_E^2
                                \prod_{j\ne\ell}\bar z_{b_j}\right\rangle .
$$
令 $\mathcal P$ 为 $O,U,W$ 的非负整数线性组合，各系数不超过 $m+4$。定义
$$
                         Q(e)=\sum_{p\in\mathcal P}q_p(E)^2 .
$$
这个正半定型在盒内的迹一致有界。事实上 $\nu\sum_i q_p(I_i)^2\le2\nu\sum_i G_{\rm lat}(p,I_i)^2\le C$。有
$$
                         |S_\ell(e)|\le C Q(e).                      \tag{4}
$$
取 $p=O+t b_\ell$ 在非负整数上插值，用 (2) 对 $t$ 取一次项即可。当 $b_\ell=W$，其余全部是 $U$，所以不会用到 $G_{\rm lat}(W,W)$；$b_\ell=U$ 时也无此项。这里 $G_{\rm lat}(U,U),G_{\rm lat}(W,U)$ 均有界。下文同样使用一个直接推论。对一组正标签 $O$ 及至多两枚从端点编号中选出的正标签，其余保留的端点为负，另有 $d$ 枚负标签 $\bar z_E$，若总荷平衡，该平面矩的模至多为 $C Q(e)^{d/2}$。只需用 $\mathcal P$ 中相应组合插值，多项式在每个变量次数至多 $m+4$，所保留的正负端点不会同时含 $W$。

## 两个端点改用第三色

对 $\ell<j$，写
$$
   D_{\ell j}(e)=\left\langle z_O^m\bar z_E^2 Y_{b_\ell}Y_{b_j}
                                   \prod_{a\ne\ell,j}\bar z_{b_a}\right\rangle .
$$
证明这个对称二次型的迹范数一致有界。它单独指定两个端点的接合，在三色时也要保留。

令
$$
  B_0=z_O^{m-2}\prod_{a\ne\ell,j}\bar z_{b_a},\qquad
  R_1=X_{b_\ell}+\mathrm iY_{b_\ell},\qquad
  R_2^\pm=X_{b_j}\pm\tfrac{\mathrm i}{2}Y_{b_j}.
$$
固定任意实 $t$，考察关于 $s$ 的整函数
$$
    F_\pm(s,t)=
      \left\langle B_0(R_1+\mathrm i)(R_2^\pm-\mathrm i)
                         e^{\mathrm i s z_O-\mathrm i t\bar z_E}\right\rangle .
$$
它在 $s$ 的下半平面无零或恒零。确实正向沿 $z_O$，$\Re(\mathrm i s)>0$。带号的 $-\mathrm i t\bar z_E$ 在每个点都只是锥的实部条件取等的边界值，即纵向系数纯虚、横向系数实。其余固定标签用[实锥管 (1)](../../continuity/cone-source.md#实铁磁图)的共同纵轴 $X$ 依次偏导。$R_1,R_2^\pm$ 也为允许的锥方向，给导数另加纯虚常数仍保右半平面稳定。事实上对每个逼近多项式先在开半平面取参数，沿相应参数的对数导数有正实部或为零，故加非零纯虚常数后不为零。作边界特化再用 Hurwitz。固定图可先添小正纵场，所有极限均在固定紧集上一致。整个实系数性质直接由展开核对。去掉 $Y$ 奇项后，保留
$$
     (R_1+\mathrm i)(R_2^\pm-\mathrm i)
       \ \rightsquigarrow\
       1+\mathrm i(X_{b_j}-X_{b_\ell})+
                    X_{b_\ell}X_{b_j}\mp\tfrac12Y_{b_\ell}Y_{b_j}.
$$
对线性项，配平使两指数的总次数为奇数，其余则为偶数。故 $F_\pm$ 的 $s$ 系数均实，在 $F_\pm(0,t)\ne0$ 时
$$
                  F_\pm(0,t)\,\partial_s^2F_\pm(0,t)
                                    \le (\partial_s F_\pm(0,t))^2 . \tag{5}
$$
这里可用实根整函数的一阶乘积展开。固定图上 $F_\pm$ 至多指数型，实系数和下半平面无零给全部零点为实，指数一次因子对二阶对数导数无贡献。

由 $\langle B_0\rangle\to (m-2)!\,C_{m-2}>0$，有
$$
                        F_\pm(0,0)\ge c>0 .
$$
确实带两个 $X$ 的保留项非负，按端点配对，两个 $Y$ 互接的部分也包含在 $X$ 项中，权相同。增加常数正是为了使这个下界不必依赖再开一对端点的质量。

令
$$
 Q_+(e)=Q(e)+
    \left|\left\langle B_0 z_O\bar z_E
                         Y_{b_\ell}Y_{b_j}\right\rangle\right|^2 .
$$
新增的是迹有界的正半定型，因为相应线性系数在每个 $E=I_i$ 时一致有界。可先将两个 $Y$ 改成两个 $X$，放开它们互接的限制，再用 (2) 和一次插值。对 $d=0,1,2$ 在 $s=0$ 取 $d$ 阶导数。按荷配平，只会剩下 $0\le n\le d+2$ 次的 $t$ 幂。除含两个 $Y$ 的项外，所有 $t^n$ 系数由 (4) 后的平面估计上控为 $C Q_+(e)^{n/2}$。含两个 $Y$ 时必须 $n=d$。当 $d=0,1$ 已在上述界内，$d=2$ 时恰贡献 $\mp t^2 D_{\ell j}(e)/4$。

若 $Q_+(e)>0$，取 $t=\epsilon Q_+(e)^{-1/2}$，$\epsilon>0$ 为足够小的固定常数。则 $F_\pm(0,t)\ge c/2$，其一阶导数有界，二阶导数去掉 $\mp t^2 D_{\ell j}(e)/4$ 后有界。由两种符号的 (5) 得
$$
                       |D_{\ell j}(e)|\le C Q_+(e).
$$
$Q_+(e)=0$ 时可让实 $t$ 任意大。故所求迹范数一致有界，因为在该二次型的正负特征向量上分别求和至多为 $C\operatorname{tr} Q_+$。

## 分解与收敛

格点上的精确等式是
$$
   \langle S Y_E^2\rangle
          =\tfrac12 P(e)-\tfrac14\sum_{\ell=1}^m S_\ell(e)
                                  +\sum_{\ell<j}D_{\ell j}(e).       \tag{6}
$$
对编号实配对逐项核对。在 $P$ 内，若两枚测试标签互接，除去这对的颜色因子二就给左边。若正测试标签接 $b_\ell$，负测试标签必接根。$S_\ell$ 中 $b_\ell$ 接任一枚负测试标签时恰有两倍这样的接法，故相消。$S_\ell$ 中 $b_\ell$ 接 $b_j$ 时，$S_j$ 亦有同一接法，且各比 $D_{\ell j}$ 多一份颜色因子二，故最后一项相消。

在本页的二次型规范，$A_L$ 的读数等于 (6) 左边乘 $2/m!$。于是
$$
               A_L=\frac{P+P^{\mathsf T}}{2m!}+T_L,\qquad
                                   \sup_L\|T_L\|_1<\infty .
$$
先在删掉根邻域的盒内工作。令 $J_n$ 为套叠有限维分格投影且强趋于恒等，$Q_n=I-J_n$。由 (3) 知
$$
                \lim_{n\to\infty}\limsup_L\|P Q_n\|_2=0 .
$$
否则可取一行，投影后的二阶范数有正下界，以该行的归一投影为 $e$，它沿 $n\to\infty$ 弱趋零，必要时先在格盒上平均，不改变内积，和 (3) 矛盾。由 (6) 的逐点上界或[平均核界](degree.md#从弱零窗到算子范数)有 $\|A_L\|_2\le C$。因此
$$
   \|Q_n A_L Q_n\|_2^2
       \le C\|P Q_n\|_2 + C\|Q_n A_L Q_n\|_{\rm op}.
$$
最后一项由[算子范数收敛 (3)](degree.md#结论)及极限核紧性在相同次序趋零。对固定 $n$，至少一侧乘 $J_n$ 的部分由算子范数收敛直接得到二阶范数收敛。由此得 (1)，最后用 $2\rho<3$ 送删去的根邻域到零。
