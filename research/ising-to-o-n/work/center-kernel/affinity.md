# 逐点推进切面时的条件亲合度

## 一　同一组实际记录上的两个倾斜

沿用[较长柱](longer.md)。第 $j-1,j$ 层分别为 $U,X$，$2\le j\le L$。置
$$
    F(x)=\tfrac12\log(d_j(x)/a_j(x))=-jv_j(x),
$$
这里 $v_j$ 按[能量读数](band.md)定义。令 $P$ 为这两层的原律，$P^b$ 为乘以 $e^{bF(X)}$ 再归一的律，$b=1,2$。给定 $U$ 后，$b=1$ 为半倾斜，$b=2$ 为满倾斜。写
$$
    J_b=\mathbb E\log\mathbb E[e^{bF(X)}\mid U]-b\mathbb E F(X).
$$
全文无下标的期望都在原律 $P$ 中计算。由[单侧代价](../center-plane/contraction.md#只看半柱对数比)、[条件反熵](../center-time/reverse.md#真实条件倾斜)及[真实层能带](band.md#一结论)，
$$
  J_1\le \Delta_j,\qquad
  J_2\ge2(A_j-V_0),\qquad
  J_2/2-J_1\ge R_{j-1}-V_0 .
                                                                    \tag{1}
$$
$A_j$ 是原一步代价。最后式可直接用 $A_j=R_{j-1}+\Delta_j$。

采用任意预定的格点次序 $1,\ldots,n$，$n=|\Lambda|$。依次以 $X_s$ 换掉 $U_s$，写
$$
   Z_s=(X_{\le s},U_{>s}),\qquad
   W_s=(X_{<s},U_{>s}),\qquad
   L_s^b=\log\mathbb E[e^{bF(X)}\mid Z_s].
$$
这里下标 $s$ 只数横截面中的格点，$Z_0=U$，$Z_n=X$。条件于 $Z_s$ 后，尚未给出的 $X_{>s}$ 和已换掉的 $U_{\le s}$ 独立，因为层间边逐点连接，所以再给出全体 $U$ 不改 $L_s^b$。故增量 $D_s^b=L_s^b-L_{s-1}^b$ 恰是切换这一点时，新给出的 $X_s$ 关于先前记录的条件对数似然，方向为 $P^b$ 对 $P$。

**命题。** 定义切面上的非负量
$$
             K_s=L_s^2/2-L_s^1 .
$$
这里上标 $2$ 表示满倾斜。$e^{-K_s}$ 是给定 $Z_s$ 后两份尚未读入的 $X_{>s}$ 条件律的 Hellinger 亲合度，即两密度平方根乘积的积分。$K_n=0$。有与柱宽、$j$、次序无关的常数使
$$
 \boxed{\begin{aligned}
     &\mathbb E K_0\ge H_{j-1}=R_{j-1}-V_0,\\
     &\sum_{s=1}^n\mathbb E(D_s^1)^2
             +\sum_{s=1}^n\mathbb E\operatorname{Var}(L_s^1\mid W_s)
                      \le C_\beta\Delta_j,\\
     &\sum_{s=1}^n\mathbb E(K_s-K_{s-1})^2
                      \ge c_\beta H_{j-1}-C_\beta\Delta_j,\\
     &\sum_{s=1}^n\mathbb E\operatorname{Var}(K_s\mid W_s)
                      \ge c_\beta H_{j-1}-C_\beta\Delta_j.
 \end{aligned}}                                                       \tag{2}
$$
这里右边的量只用原模型。每个切口的方差只需移动 $X_s$ 这一点。故在[共用层距](window.md#二所有长度共用同一批层距)上，若中心异常且 $\Delta_j\le\epsilon H_{j-1}$，取充分小固定 $\epsilon$，最后两行的下界都是 $c\log j$，并且同时对每个次序成立。

## 二　单点熵与方差

先看任一 $b=1,2$。在所有已给定的坐标下，$X_s$ 的单点条件密度相对于单点先验有固定正上下界，$P,P^b$ 都一样。事实上每点只与有限个水平邻点以及另一层一处相连，半柱端向量的对数在单点改变时也只付固定常数，由从中间层伸向半柱的一对竖向自旋的作用有界得到。只给定部分坐标用混合即可。因此 $|D_s^b|\le C_\beta$。同时
$$
      \mathbb E[e^{D_s^b}\mid Z_{s-1}]=1,
         \qquad J_b=\sum_s\mathbb E(e^{D_s^b}-1-D_s^b).
$$
第一式可先给定 $U,X_{<s}$ 使用似然鞅，再用上节的条件独立。于是
$$
                J_b\asymp_\beta \sum_s \mathbb E(D_s^b)^2 .          \tag{3}
$$

给定 $W_s$，$L_s^b$ 只读 $X_s$，而 $L_{s-1}^b$ 只读 $U_s$。两点的条件密度正比于
$\alpha(u)e^{\beta u\cdot x}\gamma(x)$，给定 $U_s$ 后的 $X_s$ 条件密度至少为只给 $W_s$ 时的 $e^{-4\beta}$ 倍。故
$$
        \mathbb E[(D_s^b)^2\mid W_s]\ge
                 e^{-4\beta}\operatorname{Var}(L_s^b\mid W_s).
$$
反过来，$L_{s-1}^b$ 是给定 $U_s,W_s$ 后 $e^{L_s^b}$ 条件均值的对数。固定 $W_s$ 时 $L_s^b$ 在 $X_s$ 上振幅至多 $2C_\beta$，由上述 $D_s^b$ 界及两点全支撑即得。因此
$$
  \left|L_{s-1}^b-\mathbb E[L_s^b\mid U_s,W_s]\right|^2
           \le C_\beta\operatorname{Var}(L_s^b\mid U_s,W_s).
$$
减去条件均值再平方，按 $W_s$ 平均并结合 (3)，得到
$$
                  J_b\asymp_\beta
                        \sum_s\mathbb E\operatorname{Var}(L_s^b\mid W_s).
                                                                    \tag{4}
$$
由条件平方根似然定义得 $K_s\ge0$ 及 $\mathbb E K_0=J_2/2-J_1$。对两类平方和分别使用
$|a/2-b|^2\ge |a|^2/8-|b|^2$，由 (1)、(3)、(4) 得 (2)。

## 三　局部读数中留下的差距

给定 $W_s$，记 $P_s^b$ 为在 $P^b$ 下 $X_s$ 的条件律，$P_s^0$ 对应原律。此处对条件使用同一个给定构形。则
$$
    \frac{dP_s^b}{dP_s^0}(x)
              =\frac{\exp L_s^b(x)}{\mathbb E[\exp L_s^b\mid W_s]} .
$$
由于先前的振幅界，这个密度及其倒数均一致有界。用两份独立样本写方差，指数在有界区间上的增量双向可比于输入增量，故 (4) 又等价于
$$
     \sum_s \mathbb E
       \int \left|\frac{dP_s^b}{dP_s^0}-1\right|^2dP_s^0
                     \asymp_\beta J_b .                              \tag{5}
$$
所以若异常，满倾斜与半倾斜的差距必须出现在同一批逐点条件分布上，平方和都按**原来的** $W_s$ 分布平均。单点处始终有统一密度比上界。未给出的是从半倾斜的条件律控制满倾斜的条件律；在当前格点以外仍有一整段尚未读入的层面，先平均再开平方与先开平方再平均的差正是 $K_s$。
