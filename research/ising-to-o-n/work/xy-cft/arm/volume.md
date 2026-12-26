# 整体积内近邻键的非均匀改强与正磁单位

**原格推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$，置 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$G(x)=E[s_0\cdot s_x]$，
$$
          X_R=\sum_{x\in Q_R}G(x),\qquad a_R=X_R/R^3 .
$$
这里比较整个体积内的实际形变，支撑不受[稀疏移动](move.md)的维数要求。关键是将一枚试读键的局部位移界和改后图的二点上界同时证明。未用柱曲率、普通盒和相对下增长或磁场收敛。

## 真实改强与结论

$a,b$ 遍历三个正坐标向，给任意有限实表 $u_{ab}(i)$。将从 $i$ 到 $i+a$ 的键强改成
$$
            J_u(i,a)=\beta_\chi+\sum_b[u_{ab}(i-b)-u_{ab}(i)].
                                                                    \tag{1}
$$
固定 $\kappa>0$、$K<\infty$，设
$$
     \operatorname{supp}u\subset Q_R,\qquad
      \|u\|_\infty\le K R^{-\kappa},\qquad
      \|u\|_2\le K R^\gamma .                                      \tag{2}
$$
$\gamma>0$ 是下文选定的小常数。$R$ 充分大时 (1) 自动铁磁。用自由态读数，记作 $E_u$。定义 $k(x)=a_{1\vee|x|_\infty}$，对偶数 $j\ge2$ 置
$$
      W(x_1,\ldots,x_j)=
             \sum_{\pi\text{ 完美匹配}}\prod_{\{l,m\}\in\pi} k(x_l-x_m).
$$
有只依赖 $\kappa$ 及原模型的 $\gamma,\nu>0$，使对任意 $x_l\in Q_{L R}$，$L$ 固定，各 $F_l$ 取一个实自旋坐标或复自旋及其共轭，均有
$$
 \boxed{\quad
   \left|E_u\prod_l F_l(x_l)- E\prod_l F_l(x_l)\right|
               \le C_{j,L,K} R^{-\nu} W(x_1,\ldots,x_j) .
       \quad}                                                      \tag{3}
$$
允许点腿落在改动处或重合。两点时右边就是 $C R^{-\nu}a_{1\vee|x_1-x_2|_\infty}$。对相隔至少 $cR$ 的两或四个磁点，按每腿 $a_R^{-1/2}$ 读取后相差 $O(R^{-\nu})$。对任意固定个磁窗，逐腿系数模至多 $C R^{-3}a_R^{-1/2}$，可在同一盒内任意重叠，误差仍有严格负幂。沿任意格距列，(1) 与原图在同一套正磁单位下的非零极限同列同律。

例如 $\kappa=1$ 时，允许 $O(R^3)$ 个位置上逐个不同的 $u_{ab}(i)=O(R^{-3/2+\gamma})$，符号可逐格交替。可在分立的格对间把一枚键增强、另一枚同轴键等量减弱，也可叠加全部九种移动。在无补偿的一般改强中，按普通二点的绝对值行和进行的比较并未覆盖这种幅度。

## 暂留一个辅助球

由[严格普通磁幂](../../large-charge/magneticpower.md)取 $0<\eta<1/2$ 满足 $G(x)\lesssim (1+|x|_\infty)^{-1-\eta}$。取
$$
       \sigma=\min(\kappa/8,1/16),\qquad
       \gamma=\sigma\eta/200,\qquad
       N=\lceil R^{2\gamma}+1+\log R\rceil .
$$
[位置比较与滑动红外](../../infrared/scale.md)给
$$
     G(x)\lesssim k(x)\lesssim(1+|x|_\infty)^{-1-\eta},
        \qquad k(x)\lesssim_c k(y)
           \quad(1+|x|_\infty\ge c(1+|y|_\infty)).                \tag{4}
$$
后式用 $X_l/X_m\lesssim(l/m)^2$ 于 $l\ge m$，及固定倍率比较。

为同时处理任意远的测试，置 $\widehat k(x)=\max(k(x),R^{-12})$，以 $\widehat W$ 表相应匹配和。固定倍数盒内，充分大 $R$ 时这不改变 $k,W$，因 $a_l\ge l^{-3}$。在全格保留 (4) 右侧的位置比较，衰减上界把距离截至 $R$ 即可。

令 $\mathcal U$ 为 (2) 所许的表，$\mathcal V$ 为同一支撑内二阶范数至多 $R^{-\sigma}$ 的所有表，$0<t\le1$ 时置
$$
   \mathcal P_t=t(\mathcal U+\mathcal V),\qquad \rho_t=tR^{-\sigma},
       \qquad M(t)=\sup_{p\in\mathcal P_t}
           \sup_{x,y\in\mathbb Z^3}\frac{G_{J_p}(x,y)}{\widehat k(x-y)} .
$$
$G_{J_p}(x,y)=E_p[s_x\cdot s_y]$。在 $t=0$ 取 $\mathcal P_0=\{0\}$。$M(0)\lesssim1$，$M(t)\ge c>0$。对固定的 $R$，$M$ 在 $[0,1]$ 上连续。确实指数倾斜只用有限多个格点，系数表有界，因而对所有模不超过一的测试有统一连续性，分母又至少 $R^{-12}$。记 $M=M(t)$。全部允许的实图都铁磁，且相对于原图的作用正是[键能量格差](gradient.md)的 $V(p)$。故
$$
                     1\le E e^{V(p)}\le e^{C_K N}.
                                                                    \tag{5}
$$
复表的模上界只需实部，亦可由 (1) 所用的实线性作用直接读取。

## 一枚试读键

固定磁词 $H=\prod_l F_l(x_l)$，试读键 $B_i=s_i\cdot s_{i+a}$，记
$$
      C_p(i)=\operatorname{Cov}_{J_p}(H,B_i),\qquad
      r_i=\min\big(R,1+\min_l |x_l-i|_\infty\big),\qquad
      A_i=M^{1+j/2}\,\widehat W\, r_i^{-1-\eta}.
$$
对 $i\in Q_{R+3}$，$|i'-i|_\infty\le\min(R,r_i/8)$ 及 $p\in\mathcal P_t$，由[两组协方差](../../os/cluster.md)和 (4)，有
$$
                         |C_p(i')|\lesssim_j A_i .                 \tag{6}
$$
确实试读键两腿要接到 $H$ 的两个不同标签 $x_l,x_m$。两条连接中较长的一条付 $C M \widehat k(x_l-x_m)$，另一条付 $C M r_i^{-1-\eta}$。其余配对各付 $M \widehat k$。复坐标可按实分量分别估计。$r_i$ 有界时 (6) 也容许把 $i'$ 移动一个固定格步。

对任意 $p\in\mathcal P_t$ 定义局部量
$$
       h_i(p)=\sum_{1\le m\le R}^{\rm dyad}
                           m^{-1}\|p\mathbf1_{i+Q_{4m}}\|_2 .
$$
下面证明统一位移界
$$
 \boxed{\qquad
       |C_p(i+b)-C_p(i)|
          \lesssim_{j,K} N^{30} A_i
                       \big(r_i^{-1}+h_i(p)/\rho_t\big)+ R^{-12}.
       \qquad}                                                     \tag{7}
$$
此处 $r_i$ 是点距，$\rho_t$ 是辅助球半径。所有字母 $x_l$ 的位置固定。证明不会在获取 $M$ 的系数集合外使用任何二点上界。

## 不离开系数集合的实参数比较

将 $p=u'+v'$ 分成两部分，$u'\in t\mathcal U,v'\in t\mathcal V$。取任意位置子表 $I$，令 $p_0=p\mathbf1_{I^c}$，$z=p\mathbf1_I$。对 (6) 的 $i'$，
$$
       |C_p(i')-C_{p_0}(i')|
                   \lesssim N^3 \frac{\|z\|_2}{\rho_t}\, A_i +R^{-18}.
                                                                    \tag{8}
$$
若 $\|z\|_2\ge \rho_t/2$，直接用 (6)。零差时亦然。否则置 $\theta=\arcsin(\|z\|_2/\rho_t)$，先走两条参数线
$$
 \begin{aligned}
  p_1(l)&=u'\mathbf1_{I^c}+\cos l\,v'\mathbf1_{I^c},\\
  p_2(l)&=p_1(l)+\sin l\,\rho_t z/\|z\|_2,\qquad 0\le l\le\theta .
 \end{aligned}
$$
两者在 $[0,1]$ 内都属于 $\mathcal P_t$，由辅助部分支撑不交及二阶范数即得。$p_2(0)=p_0$。从 $p_2(\theta)$ 到 $p$ 还须恢复 $v'\mathbf1_{I^c}$ 的系数。用
$$
             p_3(l)=u'+v'\mathbf1_I +l\,v'\mathbf1_{I^c},
                                   \qquad \cos\theta\le l\le1 .
$$
这条线在整个 $[0,1]$ 上仍可用。所走总长度至多 $C\|z\|_2/\rho_t$。这里用的是合成表 $z$ 的范数，两份在 $I$ 上的相消也保留。

说明沿这些线上的导数。写 $Z(l)=E e^{V(p_j(l))}$，$\mathcal B(l)=Z(l)^2 C_{p_j(l)}(i')$，后者按[两份未归一矩的差](marker.md#一整壳改动的范数)解析延拓。对 $l$ 距 $[0,1]$ 至多二的复数，作用系数的二阶范数至多 $C_K R^\gamma$，故 $|Z|+|\mathcal B|\le C_j e^{C_K N}$。实区间上 $|\partial_l\log Z|\lesssim_K N$。事实上以 $p'_j(l)$ 为方向，$\log E e^{V(p_j(l))+\tau V(p'_j(l))}$ 对实 $\tau$ 凸，在 $[-1,1]$ 介于零和 $C_K N$ 之间。

在任一所读实点取长 $1/N$ 的子区间，容许点在端点。$Z$ 在其上至多相差固定倍数。按次数 $C_{j,K} N$ 的 Taylor 截断，$Z,\mathcal B$ 的函数及一阶导数在子区间上误差均可小于 $R^{-22}$。实区间上用 $|\mathcal B|\lesssim A_i Z^2$ 及多项式 Markov 不等式，再除回 $Z^2\ge1$，得导数界 $C N^3 A_i+O(R^{-19})$，证明 (8)。不要求 $Z$ 的复零点与实区间有统一距离。

## 空隙中的位移

沿用[四道空隙中的单键插值](marker.md#在空隙中单独移动中心键)。若磁点及所有作用项 $V(p)$ 与试读键至少相隔 $s\le R$，$s\ge C N^{24}$，则对 $C_p(i+q b)$ 以及两张允许图的同类差，统记为 $F(q)$，有
$$
       |F(1)-F(0)|\lesssim
          \frac{N^{22}}s\sup_{|q|\le s/(C N^3),\ q\in\mathbb Z}
                                         |F(q)|+R^{-18}.           \tag{9}
$$
给出 $N$ 变化后的常数核对。按 (5) 在复参数 $|\lambda|=2$ 对 $e^{\lambda V(p)}$ 取 Cauchy 界，在含试读键的期望中截到次数 $C_{j,K}N$，误差可取 $e^{-C_1 N}$，其中 $C_1$ 足以支付其余指数矩及 $R^{-24}$ 的精度。所有系数模的总和 $\|p\|_1\lesssim R^{3/2+\gamma}$，展开截断幂后费用至多 $\exp(C_{j,K}N^2)$。每项只有 $O_{j,K}(N)$ 枚外部位置。对每项在四条面对角上各取一条宽度 $\gtrsim s/N$ 的缝，经该文的四参数位移，获得参数区间长 $\gtrsim s/N^2$、法向投影间隙 $\gtrsim s/N^2$ 的一组构形。用次数 $\lceil N^9\rceil$ 的中心多项式，再以 $\lceil N^{2+l}\rceil$ 阶外推第 $l$ 个参数，仍得 $\exp(-C_2 N^2)$ 误差，$C_2$ 任意固定。节点数足够且中心区间长远大于次数平方，故原 Markov 估计仍得 (9)。小于门槛的 $s$ 直接用零阶界，至多把因子换成 $C N^{24}/s$。

从 $p$ 中撤去 $i+Q_m$ 里的全部表项，$m$ 从一按二幂增长到 $R$ 以内最大二幂。最初一项差用 (8)。相邻两次撤去的差用 (8) 取得 $N^3 A_i\|p\mathbf1_{i+Q_{4m}}\|_2/\rho_t$，再用 (9) 取得 $C N^{24}/\min(m,r_i)$，因为两图的空隙都至少为 $c\min(m,r_i)$，有界距离直接用 (8)。若 $m>r_i$，直接在 (9) 的实上界用 (6) 即可。末图用 (6) 和 (9) 取 $C N^{24}/r_i$。二进档数不超过 $C N$，定量余项也可取所需的 $R^{-12}$。这就证明 (7)。

## 同时封闭全部二点

对 $p\in\mathcal P_t$，从零沿直线走到 $p$。整条线都可用 (6)–(7)，局部量至多 $h_i(p)$。所求磁矩的改变量为
$$
             \int_0^1\sum_{a,b,i}p_{ab}(i)
                       [C_{\lambda p,a}(i+b)-C_{\lambda p,a}(i)]\,d\lambda ,
                                                                    \tag{10}
$$
把 $a$ 在下标中写回。置 $l_0=R^{2\sigma}$。在 $r_i\le l_0$ 用 (6)。对 $u'$ 用逐点界，对 $v'$ 用二阶范数，得
$$
   \sum_{a,b,i:\ r_i\le l_0}|p_{ab}(i)| r_i^{-1-\eta}
       \lesssim t\left(R^{-\kappa} l_0^{2-\eta}
                              +R^{-\sigma}l_0^{1/2-\eta}\right)
       \lesssim R^{-2\sigma\eta}.
$$
此处只有 $j$ 个中心，$\eta<1/2$。对 $r_i\asymp l>l_0$ 用 (7)。只计 $i\in Q_R$，包括 $r_i$ 截至 $R$ 的末档在内，每档至多 $C_j l^3$ 个位置。有
$$
     \|h(p)\|_{\ell^2(\{i\in Q_R:r_i\asymp l\})}
                 \lesssim \|p\|_2\sum_{m\le R}^{\rm dyad}
                                \frac{\min(m,l)^{3/2}}m
                 \lesssim \|p\|_2\sqrt l .
$$
确实每个系数至多在 $C_j\min(m,l)^3$ 个小盒中出现。故在此档上
$$
 \sum_{a,b,i:\ r_i\asymp l}|p_{ab}(i)|r_i^{-1-\eta}
                     [r_i^{-1}+h_i(p)/\rho_t]
       \lesssim \big(\|p\|_2+\|p\|_2^2/\rho_t\big) l^{-1/2-\eta}.
$$
二进求和至多 $C R^{2\gamma-2\sigma\eta}$。乘 $N^{30}\le C R^{90\gamma}$ 后至多 $C R^{-\sigma\eta}$。逐项绝对误差 $R^{-12}$ 可取任意预定负幂，方法是在 (8)–(9) 中把截断精度相应提高。因此也可使其乘 $\|p\|_1$ 后小于 $R^{-\sigma\eta} \widehat W$，因为 $\widehat W\ge R^{-6j}$。

将这些估计代入 (10)，得所有固定 $j$ 的改变量至多
$$
                   C_{j,K} R^{-\sigma\eta} M(t)^{1+j/2} \widehat W .
$$
这是全格的统一式，对 $j=2$ 可在所有位置对上取上确界，得到
$$
           M(t)\le M(0)+C R^{-\sigma\eta} M(t)^2 .
$$
$M(t)$ 连续，$M(0)$ 有统一上界。对充分大 $R$，上式不允许首次达到 $2M(0)$。故 $M(1)$ 有统一上界，(3) 得证，$\nu=\sigma\eta$ 可用。整个比较没有先在改后图假定磁二点衰减。

## 窗口与任意正单位

对半径 $O_L(R)$ 的任意平移盒，$\sum \widehat k(x)\lesssim_L (1+\log R)X_R$，由 (4) 分壳及 $\widehat k\le k+R^{-12}$ 即得。故全格版 (3) 用磁窗绝对权求和，每对只多付 $C_L(1+\log R)$，固定阶可吸收入任意小幂。特别对所有半径 $R$ 的盒对，改后图的磁窗二阶矩一致有界，由原图行和及二点之差的幂次即可。

沿任意格距列，在盒方差单位下分盒使用 Schwartz 绝对可和权及逐色 Wick，按[同一正单位的论证](coupling.md#全磁矩及场律)得到两图同时紧、极限同律。原图每个聚点在固定非零实测试上方差严格正，故任一图用另一套确定正单位有非零极限，该单位与盒单位之比必在正紧区间。再取比值收敛子列即得另一图有同样的极限。这保留了原图的全格距唯一性、正单位分类与共形问题，尚未给出原图的唯一性或共形证明。
