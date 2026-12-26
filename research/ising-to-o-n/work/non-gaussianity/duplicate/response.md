# 横向协方差的首阶涨落与四次响应

**研究推导，待复核。** 沿用[固定平面表改变纵窗](profile.md)的三维临界态、W、可积二荷纪录以及 $t\to\infty,\ t d^{1/4}=O(1)$。在 $tX_1$ 场下取平面平方振幅表，条件于表以后改变纵向源 $O(1)$，另加横向源 $O(\sqrt t)$。由于在表上已知纵向变化的准确信号，此实验给出一个保留全部空间方向的随机二次型。

## 两个读数

保持 $A,T_{R,g},\mathbb E_{a,t},\Pi_t$ 及极限的 $P,T_g,B_g$。以下 $h,k,\xi$ 为有号连续实窗。令
$$
 \begin{gathered}
 H_R(\xi)=\mathbb E_{a,t}X_\xi-tK_R(1,\xi),\qquad
 U_R(h,k)=t\big(T_{R,1}(h,k)-K_R(h,k)\big),\\
 C_R(h)=-\partial_2^4 A(1,0)[h,h,h,h],\quad
 B_R(\xi;h,k)=-\partial_\xi T_{R,1}(h,k) .
 \end{gathered}
$$
对任意固定有限组窗，这些读数在 $\Pi_t$ 下联合紧，且有任意固定强度的一致指数矩。与 $A$ 一同取任一极限，记为 $H,U,C,B$，其中 $B=B_1$。$H$ 是以 $K$ 为协方差的中心高斯，逐样本有 $U(1,h)=H(h)$。对任意 $z\in\mathbb R$，
$$
 \boxed{\qquad
  \mathbb E\exp\left\{
        H(\xi)+z U(h,h)
        -\tfrac12 K(\xi,\xi)-z B(\xi;h,h)-\tfrac16 z^2 C(h)
                \right\}=1 .
       \qquad}                                                       \tag{1}
$$
这个等式保留 $B,C$ 在积分号内，没有假定它们是确定性极限。

## 物理压强和逐表压强

对 $z<0$ 取 $\sqrt{2zt}$ 为纯虚数。令
$$
 L_R=\log\mathbb E_{a,t}\exp\big\{
       X_\xi-t K_R(1,\xi)+\sqrt{2zt}\,Y_h-zt K_R(h,h)
                                      \big\}.
$$
实 $z$ 下，充分大 $t$ 时条件期望严格正。负 $z$ 时由 $t+\xi>\sqrt{2|z|t}\,|h|$ 在窗上成立，沿虚横场无零且由反号为实。于是这里是实对数。

先作表平均，$\mathbb E_{\Pi_t} e^{L_R}$ 正是物理 $t X_1$ 场下同一指数的均值。由[全实纵场的累积量 (1)](../continuation/response/ising.md#单层与实场)，
$$
           \log\mathbb E_{\Pi_t} e^{L_R}
                           =\tfrac12 K_R(\xi,\xi)+o(1).              \tag{2}
$$
确实，一阶扣线性后的误差 $O(t^3 d)$，横向均值为零。二阶用横向反号消交叉，扣去零场协方差后误差 $O((1+t)t^2d)$。三阶在零场为零，沿场积分到 $t$ 后至多 $O((1+\sqrt t)^3 t d)$。四阶起按 $C(1+\sqrt t)d^{1/4}$ 的几何级数求和。这些误差都消失，复参数在相同的泰勒半径内。这里没有对负 $z$ 的积分取绝对值以后估计。

在条件图上，用[正规性](profile.md#条件压强的正规性)中的 $J$。对 $A$ 在 $(1,0)$ 沿 $(\xi/t,\sqrt{2z/t}\,h)$ 展开并乘 $t^2$，得
$$
 \begin{aligned}
 L_R={}&H_R(\xi)+z U_R(h,h)
       +\tfrac12\operatorname{Var}_{a,t}X_\xi\\
      &\quad-z B_R(\xi;h,h)-\tfrac16 z^2 C_R(h)+O_{\xi,h,z}(J/t).
 \end{aligned}                                                       \tag{3}
$$
因横向次数必须为偶，所有略去的单项式在乘 $t^2$ 前至少有三次 $1/t$。沿所用小圆盘的对数是真实分支。

$H_R(\xi)$ 的所有固定指数矩由条件 Jensen 和 (2) 的 $z=0$ 情形控制。$B_R,C_R$ 和条件方差都由 $C_{\xi,h}J$ 上控。要得到 $U_R(h,h)$ 的指数矩，先取 $\xi=0$，用 (2)、(3) 得 $\mathbb E_{\Pi_t}\exp(z U_R(h,h)-C_{z,h}J)$ 有界。将 $z$ 加倍，用 Cauchy 和 $J$ 的任意固定指数矩即去掉 $J$。正负两种 $z$ 都可用，极化得全部交叉读数。故 (3) 的指数一致可积。

由[纵向预测](profile.md#纵向线性和横向确定性)，条件方差在一次均值趋零，故 $H_R$ 与物理磁读数的定心相差趋零于二次均值，后者由 (2) 有所称高斯极限。有限图转动等式即 $U_R(1,h)=H_R(h)$。最后对 (3) 取极限并用 (2)，得到 (1)。

## 逐表的四次下界

在 (1) 中把 $\xi$ 换成 $z\xi$。若
$$
       K(\xi,\xi)+2B(\xi;h,h)+C(h)/3
$$
在正概率上为负，则它在一份正概率事件上小于一个严格负常数，且 $|H(\xi)+U(h,h)|$ 在该事件上有界。令 $z\to+\infty$ 即与 (1) 冲突。对 $\xi$ 的任意实倍数也用此式，故
$$
 \boxed{\qquad
     |B(\xi;h,h)|^2\le K(\xi,\xi)\,\frac{C(h)}3,\qquad
     \frac{C(h)}3\ \ge\
       B(1;h,h)^2\ \ge\ \left(\int(P h)^2\,d\pi\right)^2 .
          \qquad}                                                    \tag{4}
$$
后两步用了 $K(1,1)=1$ 和[预解式前的导数界 (2)](profile.md#纵窗的正导数)。对可数稠密窗族先同时取全测集，再按 $A_*$ 各阶导数在一致范数的连续性延拓，(4) 对所有有号连续窗同时成立。特别地，$C$ 的非负性不需要假定有号横窗的有限图特征函数只有实零点。

$B(\cdot;h,h)$ 对 $K$ 范数连续。因此它由某个 $L^2(\pi)$ 密度 $b_h$ 表示，
$$
       b_h\ge(P h)^2,\qquad
       b_h=P^{1/2}q_h,\qquad
       \|q_h\|_{L^2(\pi)}^2\le C(h)/3 .
$$
具体地，在 $P^{1/2}\xi$ 的闭包上取 Riesz 表示，再用 (2) 对非负 $\xi$ 测试即得第一项。由 (1) 在零点求导得
$$
 \mathbb E U(h,h)=0,\qquad
 \mathbb E[H(\xi)U(h,h)]=\mathbb E B(\xi;h,h),\qquad
 \mathbb E U(h,h)^2=\tfrac13\mathbb E C(h).
$$
所以只要 $P h\ne0$，表上横向方差的随机变化不能是 $o(1/t)$。取 $h=1$ 时 $B(\xi;1,1)=K(1,\xi)$，$C(1)=3$。末式也可由 $\partial_2^4 A_*(1,0)[1,1,1,1]$ 直接算出，因为在共同常数窗上 $A_*(1,s)=\sqrt{1+s^2}$。

这些是 W 及可积纪录下的必要条件。即便在某个极限中 $B,C$ 已经确定，(1) 对单一 $h$ 才直接识别 $U(h,h)$ 与纵向磁场的联合高斯律，尚未给一般的条件方差下界来否定 (4)。
