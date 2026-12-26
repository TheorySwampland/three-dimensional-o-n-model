# 强轴二点的远处起伏由二荷响应控制

**原格推导，待复核。** 取[高阶纵向响应](moment.md)的三维临界自由 XY、W、$0<h\le H_s,\ 0\le\lambda\le A/\Gamma_s$。根 $a=0$，记
$$
   T(x)=\langle X_0X_x\rangle,\quad C(P)=\langle\cos(P\cdot\theta)\rangle,
   \quad L(P)=\operatorname{Cov}(X_0,\cos(P\cdot\theta)),\qquad
                       m=\langle X_0\rangle .
$$
下文 $L(F)$ 对一般实读数表示它与 $X_0$ 的协方差。设
$$
                     \sum_i L(2i)\le C_* m\Gamma_s .                 \tag{1}
$$
这里只用定点的物理协方差之和，不用无限体积的导数交换。写 $g_t=a_t^2$，其衰减指数为 $q=2\Delta<3/2$。

## 结论

取 $R\ge 10s$ 为整数，$K=R/s$。固定 $B<\infty$。有只依赖模型的 $p_*>q$，使得只要 $a_s/m\le K^B$ 就有
$$
 \boxed{\qquad
      0\le\operatorname{Av}_{x\in Q_R} [T(x)-m^2]
                            \lesssim g_s K^{-p_*},
       \qquad Q_R=\big([3R,4R)\times[0,R)^2\big)\cap\mathbb Z^3 .
       \qquad}                                                       \tag{2}
$$
常数可另依赖 $A,B,C_*$。因[零场二点](../normalization.md)在这个盒内至少是 $c g_R$，而 $T\ge G_0/2$，(2) 将排除 $m/a_s\to0$。

## 两个初值

在所有 $1\le t\le s$，有
$$
 \begin{aligned}
             C(j-k)&\lesssim g_{\min(s,1\vee |j-k|)},\\
     C(j+k)&\lesssim_c (t/s)^\theta g_t
                       \quad(ct\le|j-k|\le 2t)
 \end{aligned}                                                       \tag{3}
$$
其中 $\theta>0$ 固定，$c$ 任意固定正数。第一行见[混合场的一荷估计](../pulse/alltime.md#一条指定的实路)。说明第二行的定量性。由[齐次混合场上界](turn.md#结论)，在边长 $5t$ 的盒上用[分盒熵测试 (2)、(5)](../pulse/entropy.md#分盒一次磁化的平方)，每盒的熵代价至多 $C(t/s)^3$，故 $C(j+k)$ 的二点均值至多 $C g_t(t/s)^\alpha$，某个固定 $\alpha>0$。固定 $k-j$ 在所示距离内，[坐标与面对角的一步差分](../pulse/entropy.md#从均值到点态)给其 $ct/10$ 邻域上逐步差至多 $C_c g_t/t$。这里 $C(j+k)=\langle X_jX_k\rangle-\langle Y_jY_k\rangle$。在半径 $(c/20)t(t/s)^{\alpha/4}$ 的邻域平均，第二行即成立，可取 $\theta=\alpha/4$。半径不足一时只取该位移本身也满足所需的平均代价。

又记 $B_{jk}=L(X_j X_k)$，则
$$
               L(j+k)\ge B_{jk}\ge m|T(j)-T(k)| .                   \tag{4}
$$
右边为[强轴行列式 (3)](order.md)。左边用 $L(Y_jY_k)\le0$。这是因为给定 $|X|$ 后两轴符号独立，$X_0$ 的条件均值递增、$Y_jY_k$ 的条件均值递减，振幅律有格条件。

## 双份内积

在两份独立角 $\alpha+\delta,\alpha-\delta$ 中，以
$$
      [P,D]=E[\sin\alpha_0\sin(2P\cdot\alpha)
                       \sin\delta_0\sin(2D\cdot\delta)]
$$
定义整数荷表指标上的 Gram 矩阵。由[异色二点势](../erasure/maximum.md#一个带标位置的正半定式)的双份展开，每个正系数余弦项变为两层相同余弦因子的乘积，故此矩阵半正定。二次场也一样。直接按两份物理角展开有
$$
     2[P,D]=L(P+D)C(P-D)-C(P+D)L(P-D),\qquad
                       2[P,P]=L(2P).                               \tag{5}
$$
用 $2\sin\alpha_0\sin\delta_0=X'_0-X_0$ 即得。可以先作有限图，对每个固定有限子矩阵送极限。

以下以 $Q$ 表一座边长 $t$ 的格盒，$t$ 为二的幂，$1\le t\le s$。用 $F_Q$ 表其中均匀概率，写
$$
        d_Q=\frac{L(X_{F_Q}^2)}{m g_t},
        \qquad
        u_Q=\frac{\operatorname{Av}_{i\in Q'}L(2i)}{m b_t},
        \qquad Q'=Q+4t e_1,\quad H_t^*=1+\log^+(a_t/m).
$$
对小的固定 $\kappa>0$，
$$
      e_Q=\operatorname{Av}_{j,k\in Q}
                    \mathbf1_{|j-k|\ge\kappa t}\frac{B_{jk}}{m g_t}.
$$
取 $P=i\in Q'$，$D=j+k-i$。$j,k$ 只取上式的分离对，平均均按原 $Q^2$ 作分母。由[合格壳三点下界](../../embedding/association/harmonic-bridge.md#结论)和 Ginibre，
$$
                      C(2i-j-k)\gtrsim_\kappa b_t g_t .
$$
设 $V_i$ 为 $j+k-i$ 所对应 Gram 向量在上述分离对上的平均。用 (5) 得
$$
 \begin{aligned}
       e_Q\lesssim_\kappa
       \sqrt{u_Q\,W_Q}
       +(t/s)^\theta H_t^*(d_Q+u_Q)^{1-\epsilon},\qquad
       W_Q=\frac{\operatorname{Av}_{i\in Q'}\|V_i\|^2}
                                                 {m b_t g_t^4} .
 \end{aligned}                                                       \tag{6}
$$
确实 (5) 第一项为 $L(j+k)C(2i-j-k)$，用 (4)。第二项的 $C(j+k)$ 用 (3)，其余 $L(2i-j-k)$ 的平均用[高阶响应 (1)](moment.md#结论)，删去分离限制只增，取 $n=1$。左端内积对 $i$ 用 Cauchy。$0<\epsilon<1$ 可任意小但固定。

## 两对近点的核

给定 $R$，取长方体
$$
           E_R=\big([2R,10R)\times[-R,4R)^2\big)\cap\mathbb Z^3 .
$$
以下 $Q\subset E_R$，因而所有普通窗距根均至少 $t$。边长 $t$ 的盒遍历全部平移，定义
$$
 \begin{gathered}
    D_t=R^{-3}\sum_{Q\subset E_R,\ \ell(Q)=t} d_Q,\qquad
    F_t=R^{-3}\sum_{Q\subset E_R,\ \ell(Q)=t} e_Q,\qquad
    U_t=\Gamma_s/(R^3 b_t),\\
           D_t^*=\max_{r\le t,\ r\ {\rm 二进}}
                                      (r/t)^\omega D_r .
 \end{gathered}
$$
其中 $0<\omega<3-2q'$，$q<q'<3/2$。由 (1)，$R^{-3}\sum_Q u_Q\lesssim U_t$。断言
$$
                R^{-3}\sum_Q W_Q
                  \lesssim_\kappa H_t^*(D_t^*+U_t)^{1-\epsilon}.
                                                                    \tag{7}
$$

对 $V_i$ 的两份指标 $j+k-i$、$l+n-i$ 应用 (5)，舍去非正项。上盖为
$$
       \tfrac12 C(j+k-l-n)\,L(j+k+l+n-2i).
$$
普通四腿用配对上盖和 (3)，因为 $j,k$ 及 $l,n$ 在各自一对内分离，故第一个因子至多
$$
 C_\kappa\big[g_{1\vee|j-l|}\,g_{1\vee|k-n|}
                +g_{1\vee|j-n|}\,g_{1\vee|k-l|}\big].
$$
在这个上界以后就可去掉原有的两对分离限制。只估第一种交叉方式，另一种对称。按两对距离取二进 $r,v\le t$，将 $(j,l)$ 限在同一边长 $r$ 的子盒 $I\subset Q$，$(k,n)$ 限在同一边长 $v$ 的子盒 $J\subset Q$，核上界取 $C g_r g_v$。这里子盒族只需有界重叠且是 $Q$ 内的固定平移规则，数目分别为 $O((t/r)^3),O((t/v)^3)$。例如对距离小于 $r/4$ 的一对，每轴以步长 $r/2$ 布置边长 $r$ 的区间，在两端也取贴边区间；同点可用单位格，最大档直接取 $Q$。将距离分到至少四倍的最小可用二进长度，除最后一档外都满足上述覆盖，核上界由固定倍率比较成立。

对给定 $I,J$，再平均 $i\in Q'$，有
$$
 \begin{aligned}
    &\operatorname{Av}_{j,l\in I,\ k,n\in J,\ i\in Q'}
                                      L(j+k+l+n-2i)\\
    &\qquad\lesssim
      m b_t g_r g_v H_t^*
                 (d_I+d_J+2d_{I,J}+u_Q)^{1-\epsilon},\\
    & d_{I,J}=\frac{L(X_{F_I}X_{F_J})}{m a_r a_v}.
 \end{aligned}                                                       \tag{8}
$$
这正是[两个不同大小的普通窗](moment.md#两个不同大小的普通窗)，取 $n=2$，非负 Fourier 响应使指定四腿项可单独保留。这里 $d_I,d_J$ 只读一次场响应，各按自己的边长定标。

以 $(r/t)^3(v/t)^3$ 为每个子盒对的平均权，总质量有常数上界。对每个 $Q$，$d_{I,J}$ 的这一平均至多是 $C d_Q$，因为每点覆盖数有界且 $a_r a_v\ge g_t$。而对 $Q$ 再以 $R^{-3}$ 求和，$d_I$、$d_J$ 的均值分别至多 $C D_r,C D_v$。对每个固定的子盒相对位置，平移 $Q$ 时子盒也逐点平移，不会出界。用凹性移出幂。除 (8) 的费用外，原来从 $Q^4$ 的平均改成子盒平均还有 $(r/t)^3(v/t)^3$，并有第一种交叉的核 $C g_r g_v$。因此在 (7) 的单位下这两档的总系数至多
$$
 C_\kappa (r/t)^3(v/t)^3(g_r/g_t)^2(g_v/g_t)^2
                         \big[(t/r)^\omega+(t/v)^\omega\big]
         \lesssim_\kappa (r/t)^{3-2q'-\omega}(v/t)^{3-2q'-\omega}.
$$
二进求和收敛，得 (7)。这一步只用 $q<3/2$，允许两个普通窗任意接近。

## 收回近对

由 (6)、(7) 和 Cauchy，
$$
  F_t\lesssim_\kappa
     \sqrt{U_t H_t^*}\,(D_t^*+U_t)^{(1-\epsilon)/2}
             +(t/s)^\theta H_t^*(D_t^*+U_t)^{1-\epsilon}.          \tag{9}
$$
取 $\kappa$ 为二的负整数幂。若 $t\ge1/\kappa$，未计入 $e_Q$ 的近对均可放进边长 $r=4\kappa t$ 的有界重叠子盒，按 (7) 中的平移求和，
$$
                    D_t\le F_t+C(4\kappa)^{3-q'}D_r .
$$
常数 $C$ 与 $\kappa$ 无关。对 $t<1/\kappa$，用[有限步移腿](order.md#一枚实际场端与相邻两点的行列式)的同一局部切换将 $X_j,X_k$ 并到同一处，每次只动一邻边。即对该文的 $E[Q_0P_jQ_k]$ 或 $E[Q_0Q_jP_k]$ 沿一条短格路逐步移动 $k$ 处指定腿，因而 $B_{jk}\le C_\kappa L(2j)$，得 $D_t\lesssim_\kappa U_t$。

先取 $\kappa$ 使 $C(4\kappa)^{3-q'-\omega}<1/2$。固定二进 $T\le s$，用实现 $D_T^*$ 的那一档 $t$ 乘 $(t/T)^\omega$ 代入 (9)。$U_t\le U_T$，$D_t^*\le (T/t)^\omega D_T^*$，又 $H_t^*\le C[H_T^*+\log(T/t)]$。任意固定 $\epsilon>0$，余下 $(t/T)^{\epsilon\omega}$ 足以吸收此对数。故由 (9) 及吸收近对，
$$
          D_T\le D_T^*
           \lesssim_\epsilon U_T
                   +(H_T^* U_T)^{1/(1+\epsilon)}
                   +[(T/s)^\theta H_T^*]^{1/\epsilon}.             \tag{10}
$$
这里只对 $T\ge2$ 使用最后一项，$T=1$ 时直接用 $D_1\lesssim U_1$。

## 沿长盒比较两次平均

记 $\bar T_R=\operatorname{Av}_{x\in Q_R}T(x)$。对 $2\le t\le s$ 的二进档有
$$
             |\bar T_R-\bar T_{2R}|
                       \lesssim (R/t) g_t D_t .                     \tag{11}
$$
说明所用的离散 Poincaré 估计。先取 $t\ge8$，以边长 $t/4$ 的网格覆盖 $Q_R,Q_{2R}$ 及其间的长方体，只取从两盒坐标范围向外补齐到整格的长方体。每个小盒自身或相邻两盒的任一对点同在至少 $c t^3$ 座计入 $D_t$ 的盒中。由 (4)，各小盒的平均绝对起伏及相邻盒均值差的总和至多 $C (R/t)^3 g_t D_t$。在网格上按三个坐标依次走直线段，比较任意两小盒的均值。每条边经过的有序对数至多 $C(R/t)^4$，除以小盒数平方，得到平均绝对起伏至多 $C(R/t)g_t D_t$。两座原盒各占长方体体积固定比例，保留边缘的盒内起伏即得 (11)。$t=2,4$ 直接取单点小盒。$t=1$ 时该式仍可用，因相邻均值差由 (4) 和[相邻移腿](order.md#一枚实际场端与相邻两点的行列式)给 $\lvert T(j)-T(k)\rvert\le C L(2j)/m$，逐点 $B_{jj}=L(2j)/2$。

由二荷轴值单调，$b_s/b_t\le1$，故 $U_t\le K^{-3}$。选很小的 $\eta>0$，取 $t$ 为不超过 $\max\{1,s K^{-\eta}\}$ 的最大二进长度。则
$$
       g_t/g_s\lesssim K^{\eta q'},\qquad
       H_t^*\lesssim_B 1+\log K .
$$
先取 $\eta$ 充分小使 $2-\eta(1+q')>q$，再取 $\epsilon>0$ 充分小，使
$$
                \min\{3/(1+\epsilon),\,\eta\theta/\epsilon\}
                                    -1-\eta(1+q')>p_*>q .
$$
由 (10)、(11) 即得 $|\bar T_R-\bar T_{2R}|\lesssim g_s K^{-p_*}$，对数由严格余量吸收。$t=1$ 直接用 $D_1\lesssim K^{-3}$，此时 $s\le2K^\eta$。沿 $R,2R,4R,\dots$ 逐段求和，$a_s/m\le K^B$ 一直保留。固定 $h>0$ 下 $T(x)\to m^2$ 已在[沿射线求和](order.md#沿平行射线求和)中说明。于是得到 (2)。
