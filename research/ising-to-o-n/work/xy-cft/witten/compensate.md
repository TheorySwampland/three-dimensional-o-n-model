# 用各活跃位的预测平方补偿删位

**有限维定理，研究推导待复核。** 沿用[平均删去一位](../isolation/erase.md)的符号表、收缩 $h_i$ 与映射 $P_i=1-dh_i-h_id$。在原范数上加一项 $O(a^2)$ 的对角权后，删位估计只须控制[后验方差公式 (1)](../hodge/posterior.md#公式)的一枚方向。各行平方和可带任意预定的负系数留下。

## 范数和结论

在 $S$ 的 $n$ 位上，给定潜变量后 $b_i=\pm1$ 条件独立，均值为 $U_i$，$|U_i|\le a\le1/2$。取 $1\le j\le n$，$w$ 是 $j$ 次交错表，$w_J$ 只读 $J$ 之外的位。记
$$
  m_{k,J\setminus k}=E[b_k\mid b_{S\setminus J}],\qquad
       H_J=\sum_{k\in J}m_{k,J\setminus k}^2,\qquad
  A_M(w)=\sum_{|J|=j} E[(1+M H_J)|w_J|^2].
$$
对删后一张表，$A_M$ 按留下各位的真实边缘重新计算。令 $A=A_0(w)=\|w\|^2$，则 $A\le A_M(w)\le(1+Mj a^2)A$。另记
$$
           E_1=\sum_{|J|=j}\sum_{i\notin J} E|\partial_i w_J|^2,
                       \qquad B=A+E_1 .
$$

对每个 $|K|=j-1$，$i\notin K$，写
$$
  v_i=w_{iK},\qquad q_i=\frac{b_i}{1+b_iU_i},\qquad
  C=C^K=\operatorname{Cov}((q_i)_{i\notin K}\mid b_{S\setminus K}).
$$
同一 $K$ 的全部方向都在这一份后验下计算。置
$$
 \mathcal C=\sum_K E\langle v,Cv\rangle,\qquad
 \mathcal R=\sum_K E\sum_{i\notin K}|v_i|^2
                              \sum_{k\notin K,\ k\ne i}|C_{ik}|^2 .
$$
可用实表，复表按实部虚部分开相加。

**命题。** 对每个 $j\ge1$ 和 $L>0$，存在 $M,c_j,a_0>0$，只依赖 $j,L$，使 $a\le a_0$ 时
$$
 \boxed{\begin{aligned}
 \sum_i A_M(P_i w)
   &\le(n-j)A_M(w)+2\mathcal C-E_1-L\mathcal R+c_j a^2 B,\\
 \sum_i A_M(P_i w)
   &\le n A_M(w)+(1+c_j a^2)\mathcal C-L\mathcal R\\
   &\hspace{34mm}-(1-c_j a^2)(\|dw\|^2+\|d^*w\|^2).
 \end{aligned}}                                                     \tag{1}
$$
$d^*$ 用原概率内积。两个不等式中均可取 $c_j a_0^2\le1/2$。这里没有要求 $w$ 为闭源。

## 一对位置的代数

固定 $i\notin J$、$k\in J$、$K=J\setminus k$。下文所有条件计算先给出 $S\setminus(J\cup\{i\})$ 的位。记 $b_i=s,b_k=t$ 的四格概率为 $p_{st}$，边缘为 $\pi_i(s),\pi_k(t)$，均值为 $\mu_i,\mu_k$，协方差为 $c_{ik}$。因给定潜变量后独立，$|c_{ik}|\le a^2$，四格概率一致有正下界。并且
$$
    m_{k,K}(s)=\mu_k+\frac{c_{ik}(s-\mu_i)}{1-\mu_i^2},\qquad
             C_{ik}(s,t)=\frac{c_{ik}}{16 p_{st}^2}.                 \tag{2}
$$
$H_J^0=\sum_{k\in J}\mu_k^2$ 是删位后的权中所用的和。由 (2)，
$$
 \begin{aligned}
    |H_J(s)-H_J^0|&\le C_j a \sum_{k\in J}|c_{ik}|,\\
    E_s H_J(s)&=H_J^0+\sum_{k\in J}\frac{c_{ik}^2}{1-\mu_i^2}.
 \end{aligned}                                                     \tag{3}
$$
$E_s$ 用边缘 $\pi_i$。这里和以下在证明中 $C_j$ 表仅依赖 $j$ 的常数，可逐行改变。以后对所有 $i,J$ 或所有 $K,i,k$ 求和时，(2) 允许在 $\mathcal R$ 中用 $c_{ik}^2$ 换 $C_{ik}^2$，双向只差绝对倍数。

写 $\bar w=E_s w_J$，$\epsilon_{k,J}$ 为 $(k,K)$ 到 $J$ 的排序符号。按[删位公式 (3)](../isolation/erase.md#删位同伦)，
$$
     (P_i w)_J=\bar w+V_{iJ},\qquad
     V_{iJ}=\sum_{k\in J}\epsilon_{k,J}
            \frac{c_{ik}}{1-\mu_k^2}\sum_t\pi_k(-t)\,v_i(t).         \tag{4}
$$
特别
$$
               \sum_{J,i\notin J} E|V_{iJ}|^2\le C_j\mathcal R       \tag{5}
$$
由 Cauchy 和 $\pi_k(-t)\le3\pi_k(t)$ 即得。

## 一枚方向的协方差

对每个 $K$ 可任选不读 $b_i$ 和 $b_K$ 的行 $u_i$，无须不同 $K$ 的行合成反对称表。置
$$
   Q(u)=\sum_K E\langle u,Cu\rangle,\qquad
   D(u)=\sum_K E\sum_{i\notin K}
                \left(|u_i|^2+\sum_{k\notin K\cup\{i\}}|\partial_k u_i|^2\right).
$$
则 $Q(u)\le2D(u)$。确实先放开条件方差为二阶矩，在给定潜变量的乘积律上用[得分分部积分](../hodge/posterior.md#公式)，交叉项是
$E[(\partial_k u_i)(\partial_i u_k)]$，对角项由 $(1-a^2)^{-1}E|u_i|^2$ 控制。

用 $H v$ 表 $(H_{\{i\}\cup K}v_i)_i$，$m^2 v$ 表 $(m_{i,K}^2 v_i)_i$。有
$$
   D(v)\le C_j B,\qquad
   D(Hv)+D(m^2 v)\le C_j(a^4 B+a^2\mathcal R).                       \tag{6}
$$
每个原系数差分计至多 $j$ 次。给权求差分时，按 (3) 付 $C_j a \sum_{\ell\in J}|c_{i\ell}|$，其中 $i$ 是求差分的位置，$J$ 是被求差分的槽组。固定 $i,J$ 的两个系数值的平方和由边缘均方的固定倍数控制。求和后用 (2) 得末项。单个 $m^2$ 同理。

## 精确保留一个交叉项

对另一枚 $j$ 次表 $u$，写 $\tilde u_k=u_{kK}$，令
$$
                P(u,w)=\sum_{J,i\notin J} E[(E_s u_J)V_{iJ}] .
$$
先把它与 $\sum_K E\langle\tilde u,C(v-m^2v)\rangle$ 的非对角部比较。在同一对位置、同一条件下，$\tilde u_k(s)v_i(t)$ 在两式中的系数分别为
$$
              \frac{c_{ik}}{4\pi_k(t)}\pi_i(s),\qquad
              \frac{c_{ik}}{4\pi_k(t)}
                                 \frac{p_{-s,t}}{\pi_k(t)} .
$$
第一式用 (4)，第二式用 (2) 以及
$1-m_{i,K}(t)^2=4p_{+,t}p_{-,t}/\pi_k(t)^2$。

括号中的两数 $\pi_i(s)$ 与 $p_{-s,t}/\pi_k(t)$ 之差为 $s\mu_i+O(|c_{ik}|)$。首项按 $s$ 求和给 $2\mu_i\partial_i\tilde u_k$。故对 $u=w$ 或 $u=Hw$，
$$
 \left|P(u,w)-\sum_K E\langle\tilde u,C(v-m^2v)\rangle\right|
    \le C_j\left(a\sqrt{D(\tilde u)\mathcal R}
             +b_u\mathcal R+b_u a^2 A\right),                      \tag{7}
$$
其中 $b_w=1,\ b_{Hw}=j a^2$。确实首项用 Cauchy，其余单对的余项由
$C b_u c_{ik}^2(|v_k(s)|^2+|v_i(t)|^2)$ 控制，对角项用
$C_{ii}\le C a^2$。

对协方差按正性用 Cauchy，代入 (6) 及 $Q\le 2D$，得到
$$
 \begin{aligned}
     |P(w,w)-\mathcal C|
             &\le C_j\big(a^2 B+a\sqrt{B\mathcal R}+\mathcal R\big),\\
     |P(Hw,w)|&\le C_j\big(a^2 B+a\sqrt{B\mathcal R}+a^2\mathcal R\big).
 \end{aligned}                                                      \tag{8}
$$
例如第一行少掉的协方差配对至多 $\sqrt{Q(v)Q(m^2v)}$，第二行协方差配对至多
$\sqrt{Q(Hv)}(\sqrt{Q(v)}+\sqrt{Q(m^2v)})$。

加权平方展开中实际出现的是 $\sum E H_J^0\bar w V_{iJ}$。将 $H_J^0\bar w$ 换成 $E_s[H_Jw_J]$ 的总误差至多 $C_j a\mathcal R$，由 (3)、(5) 和 Cauchy 即得。

## 用预测平方差吸收余项

对保留的普通条件均值，
$$
       \sum_{J,i\notin J} E|\bar w|^2
                \le(n-j)A-(1-a^2)E_1.
$$
给这一项再挂权 $H_J^0$，有
$$
 \sum_{J,i\notin J}E[H_J^0|\bar w|^2]
   \le (n-j)\sum_J E[H_J|w_J|^2]
      -c_* \mathcal R + C_j\big(a\sqrt{B\mathcal R}+a^4 B\big) ,    \tag{9}
$$
其中 $c_*>0$。事实上在 $E_s[H_J|w_J|^2]$ 中写
$w_J=\bar w+(s-\mu_i)\partial_i w_J$。常数平方给出 $H_J^0|\bar w|^2$，另按 (3) **增加**
$$
             \frac{|\bar w|^2}{1-\mu_i^2}\sum_{k\in J} c_{ik}^2 .
$$
在增加的项中用 $E_s |w_J|^2$ 替代 $|\bar w|^2$ 至多多计 $C_j a^4 E_1$，再按 (2) 求和即给下界 $c_*\mathcal R$。混合项中权可减去 $H_J^0$，故由 (3) 及 Cauchy 共付 $C_j a\sqrt{B\mathcal R}$。剩余的平方非负，得到 (9)。

合并 (4)、(5)、(8)、(9)，得到
$$
 \begin{aligned}
    \sum_i A_M(P_i w)
       \le{}&(n-j)A_M(w)+2\mathcal C-E_1\\
         &+\big(C_j-Mc_*+C_j M a\big)\mathcal R
              +C_j(1+M)(a^2 B+a\sqrt{B\mathcal R}).
 \end{aligned}
$$
先选 $M$ 大到 $Mc_*>2(C_j+L+1)$，再令 $a$ 足够小，最后用一次二次不等式吸收混合项，得 (1) 首行。由[后验方差公式](../hodge/posterior.md#公式)，
$$
             E_1=\mathcal C+\|dw\|^2+\|d^*w\|^2-D_j(w),
                    \qquad D_j(w)\le\frac{jA}{1-a^2}.
$$
代入前可将首行余项 $c_j a^2 B$ 中 $E_1$ 的系数增大为 $c'_j a^2$，使
$(1-c'_j a^2)j/(1-a^2)+c_j a^2\le j$。这部分由 $jA_M(w)$ 支付，即得次行，最后统一常数。

## 可选的行平方系数

若只须将 $\mathcal C$ 的系数取到 $1+\epsilon$，可把负的行平方系数取到 $-c_{j,\epsilon}/a^2$。确实，对任意固定 $0<\epsilon<1$，在 $0<a\le a_0(j,\epsilon)$ 令 $M=\delta/a^2$。取 $\delta>0$ 充分小后，
$$
 \begin{aligned}
    A\le A_M(w)&\le(1+\epsilon)A,\\
    \sum_i A_M(P_i w)
       &\le n A_M(w)+(1+\epsilon)\mathcal C
           -\tfrac{c_{j,\epsilon}}{a^2}\mathcal R
             -(1-\epsilon)(\|dw\|^2+\|d^*w\|^2).
 \end{aligned}                                                      \tag{10}
$$
事实上合并式的混合项至多
$(Mc_*/4)\mathcal R+C_j M a^2 B$，取 $a_0$ 使 $M\ge1$ 且行平方仍余 $Mc_*/4$。余下的 $C_j\delta B$ 用与上面相同的代换，先使 $\delta$ 小于 $\epsilon$ 的足够小倍数，再减小 $a_0$ 即可。

给定闭源 $w_n$，照[随机无放回删位 (7)](../isolation/erase.md#只看一枚源)得 $w_r$。全过程用同一 $a$ 上界及同一 $M$。只须有
$$
  \sum_{r=j}^n\frac{1}{r}\,
    \frac{\big(E_{\rm 顺序}[(1+\epsilon)\mathcal C(w_r)
                  -(1-\epsilon)\|d^*w_r\|^2
                  -c_{j,\epsilon}a^{-2}\mathcal R(w_r)]\big)_+}
         {E_{\rm 顺序}A_M(w_r)}
                      \le C\log(2n)                                 \tag{11}
$$
即有该源的多项式代价原函数，分母为零时该比值记为零。因子 $\exp(C\log(2n)/2)$ 之外只付 $2n\sqrt{1+\epsilon}$，这是用 (10) 对同一加权范数递推至 $j-1$ 位后才换回普通范数。特别可以只估 $\mathcal C$。应用到[三扇区](../hodge/bit.md)或[全列选择](../isolation/symbol.md)时，仍须另证相关闭源的 (11)。这里没有从各个固定方向的平均方差得到资料所选方向的上界。
