# 圆周图中任意弱端的整桥也保留第三窗方差

**研究推导，待复核。** 将[整桥后的磁自配比较](../nullcone/balance.md)补到 $N=2$。在纵场下仍只观察纵轴。起报时，圆周图的两次配对使横向响应的多项式下界给出纵向协方差的多项式下界；在观测期间只用剩余的一根空轴。

## 结论

取任意有限零场铁磁 XY 图，允许任意非负耦合及任意平方半径表 $q$。实轴用 $X_i=\sqrt{2q_i}\cos\theta_i,\ Y_i=\sqrt{2q_i}\sin\theta_i$，$V$ 表零场一根实轴二点。任给非负窗 $w,f,u$，令 $h=V(w,f)>0$，按 $h$ 归一地读普通 $w\to f$ 真桥。$V_s$ 表扣完时刻 $s$ 前的真实时间后的二点，$V_*$ 表末图二点。有绝对常数 $c>0$ 使
$$
    \boxed{\qquad
           c V(u,u)\le\mathbb E_{wf} V_*(u,u)\le V(u,u).
       \qquad}                                                       \tag{1}
$$
上界逐份成立，因为圆周 Ginibre 和显式腿长使每个非负窗的二点随扣量不增。对任一真实前缀停时，用当前点和原终窗作两端，即可在给定此前资料下以 $V_s$ 代替 $V$。此时允许事后按前缀选择 $u$。全程上界亦逐份成立。

## 只读纵轴

暂在 XY 图上给纵轴 $X$ 任意非负实场。写 $C$ 为纵向协方差，$K$ 为横轴 $Y$ 的二点，$m_v=\langle X_v\rangle$。对非负窗 $v,j$，
$$
  0\le C(v,j)\le K(v,j),\qquad
  K(v,j)^2\le C(v,j)\big[C(v,j)+2m_v m_j\big].                       \tag{2}
$$
这是[两次独立配对 (3)](../../lee/partner.md#两次独立配对)。缩放各点时将半径吸收到正场和边强；从点到非负窗，对右边开方后用 Cauchy。以下允许取 $j$ 为一枚点。

取任意非负权 $d_i$，$D=\operatorname{diag}(d_i)$，两枚非负窗 $v,z$。令 $r_i=K(v,i),\ l_i=K(z,i)$。则
$$
 \boxed{\quad
 K(v,z)\gtrsim \sum_i d_i C(v,i) C(z,i)
     \min\left\{\frac{C(v,i)^2}{r_i(KDr)_i},
                \frac{C(z,i)^2}{l_i(KDl)_i}\right\} .
 \quad}                                                             \tag{3}
$$
只在 $d_iC(v,i)C(z,i)>0$ 处求和。其余位置的权可先置零。此式在纵向协方差起初非负时的证明也适用于更多分量，(2) 的第二项只在后文使用。

具体地，按[逐点停报 (3)–(6)](../onset/clock.md#两端的预测内积)从这份带场律出发，以速率 $d_i$ 独立高斯报告 $X_i$，逐点停止。令 $T_i$ 为 (3) 中最小值乘一个充分小的绝对常数 $\eta$。在 $T_i$ 或下述事件首次发生时停止该点：
$$
     K_s(a,i)\ge16 K(a,i)\quad\text{或}\quad
     C_s(a,i)\le C(a,i)/2,\qquad a=v,z .
$$
此节下标 $s$ 表报告后验。报告产生的实场不必非负。此后只用 $|C_s|\le K_s$、$K_s$ 各元为非负鞅及三阶界，见[一根空轴 (3)](../onset/clock.md#三阶界)。对 $C_s(v,i)$，停前累计漂移的绝对值均值及鞅项的二阶矩至多分别为
$$
        16 T_i (KDr)_i,\qquad
        32\cdot 16^2 T_i r_i (KDr)_i.
$$
由 $C(v,i)\le r_i$ 及 $T_i$ 的选法，第一项至多 $16\eta C(v,i)$，第二项至多 $32\cdot16^2\eta C(v,i)^2$。另一窗同样。故每点至少有一半概率读到 $T_i$。后验均值的预测内积等于初始协方差减去末时协方差均值，至多 $2K(v,z)$；又等于仍在报告的各点的 $d_i C_s(v,i)C_s(z,i)$ 积分的期望。每个未停点的乘积至少为原乘积的四分之一，证明 (3)。

## 共同层上的两次传递

反设沿一列图和窗有 $\mathbb E_{wf} V_*(u,u)/V(u,u)\to0$。使用[共同层及几乎共线的子窗 (3)–(6)](../nullcone/balance.md#剥出两端响应都可比的一层)。这部分只需零场[反平均值](../onset/clock.md#两端的预测内积)、[空轴余量的半正定性](../schur/gram.md#何处确实半正定)及指定配对的逐项正性，都包括 $N=2$。该文中一层上的 $V(w,u)V(f,u)\lesssim h$ 也可用所给的零场速率直接得出。于是任意预定 $\delta>0$ 可取新的非负子窗，仍写为 $u$，满足
$$
 \begin{gathered}
      V(u,u)=1,\quad
      \mathbb E_{wf}V_*(u,u)\longrightarrow0,\quad
      a=V(w,u),\quad b=V(f,u),\quad ab\asymp h,\\
      V(w,i)\asymp a e_i,\qquad V(f,i)\asymp b e_i
                         \quad (i\in\operatorname{supp}u),\\
      \sup_E V(u_E-\pi(E)u,u_E-\pi(E)u)\le\delta .
 \end{gathered}                                                      \tag{4}
$$
其中 $u_E=u\mathbf1_E$，$\pi$ 是支撑上的概率，$e_i=\pi_i/u_i$，去掉零权。比较常数为绝对常数。$e_i$ 只表示选层后的比例，不要求等于 $V(i,u)$。

在纵轴加 $t u$，$t\ge1$ 先固定，记 $B=1+t^2$。此场的 $C,K,m$ 仍用上节记号。令 $k=K(u,u)$。有
$$
 \begin{gathered}
     K(v,i)\le V(v,i),\qquad
     K(v,u)\ge B^{-1}V(v,u),\qquad  B^{-1}\le k\le1,\qquad
     m_v=tK(v,u) .                                                 \tag{5}
 \end{gathered}
$$
首项可由[横向响应 (1)](../../lee/partner.md#正场中一个源的两个配对终点)沿非负纵场积分。也可用带场横向桥在末图的配分比，圆周 Ginibre 使每个非负场的配分比随扣量不增。其余项用[单腿谱表示 (3)](../overlap/relative.md#先不追求小量)及旋转恒等式。

同[带场共同响应 (9)](../nullcone/balance.md#加纵场后仍有共同响应)，对固定的 $t$，在 (4) 中取 $\delta$ 充分小，就可使
$$
                  \sup_{E,F}|K(u_E,u_F)-k\pi(E)\pi(F)|
$$
任意小。其证明是用 $|u_E-\pi(E)u|\le u$ 和零场磁六阶界得该差窗的四阶小量，再与纵场权作 Cauchy，不用第二根空轴。因此对每个 $\pi(E)\ge1/8$，可在质量至少 $1-\epsilon$ 的集合 $S_E$ 上同时要求
$$
               K(i,u_E)\ge e_i/(16 B),\qquad
                        K(i,u)\le 2e_i .                            \tag{6}
$$
$\epsilon$ 在 $t$ 固定后可任取小正数，所有下文的传递常数与 $t$ 无关。

先以 $w,u_E$ 为外端。由 (4)、(5) 中 $K(w,u)\ge a/B$ 和 $K(w,i)\lesssim a e_i$，集合
$$
               S=\{i\in S_E: K(w,i)\ge a e_i/(4B)\}
$$
有 $\pi(S)\gtrsim B^{-1}$，只须 $\epsilon$ 相对 $1/B$ 充分小。由 (2)、(5)、(6)，在 $S$ 上
$$
          C(w,i)\gtrsim a e_i B^{-3},\qquad
                         C(u_E,i)\gtrsim e_i B^{-3}.                \tag{7}
$$
确实 $m_i\le2t e_i,\ m_w\le ta,\ m_{u_E}\le t$，且 (2) 分母中的 $C$ 可用对应的 $K$ 上控。

在 (3) 只于 $S$ 上取 $d_i=u_i/e_i$。因 $r_i\lesssim a e_i,\ l_i\lesssim e_i$，结合 (6)，有 $(KDr)_i\lesssim a e_i,\ (KDl)_i\lesssim e_i$。最小值至少为 $c B^{-6}$。故
$$
                   K(w,u_E)\gtrsim a B^{-12}\pi(S)
                                   \gtrsim a B^{-13}.              \tag{8}
$$
换成 $f,u_E$ 有相同结论。于是存在 $\pi$ 质量至少 $1/2$ 的集合 $H$，其上同时有
$$
         K(w,i)\gtrsim a e_i B^{-13},\qquad
         K(f,i)\gtrsim b e_i B^{-13},\qquad
                             K(i,u)\le2e_i .
$$
前两项各用违反充分小常数下界的点集作 $E$，由 (8) 知这样的点集质量小于 $1/8$，最后一项用 (6)。

再以 $w,f$ 为外端，速率仍取 $u_i/e_i$，只在 $H$ 上报告。这次 (2) 给两枚纵向协方差分别至少为 $c a e_i B^{-27},c b e_i B^{-27}$。用 (3) 得
$$
               K(w,f)\gtrsim ab B^{-108}\gtrsim h B^{-108}.         \tag{9}
$$

## 撤去纵场

以 $P(t)$ 和 $P_*(t)$ 记原图和整桥末图各自的纵场配分比。按[带场真实桥](../plateau/current.md#带场的二次型界)交换读取次序，
$$
             K(w,f)/h=\frac{\mathbb E_{wf}P_*(t)}{P(t)} .
$$
逐图有 $1\le P_*(t)\le\exp(t^2 V_*(u,u)/2)\le\exp(t^2/2)$，这里用了磁单窗界和零场圆周单调性。由 (4) 对每个固定 $t$ 有 $\mathbb E_{wf} P_*(t)\to1$。原图则由 $V(u,u)=1$ 及偶矩 Jensen 得 $P(t)\ge\cosh t$。取充分大的固定 $t$ 后再取 $\epsilon,\delta$ 及图列，所得上界与 (9) 矛盾。这就证明 (1)。
