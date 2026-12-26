# 两个尺度同时变化时的原格 Maxwell 二次型

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY。假设临界标准柱曲率全尺度一致有界，$\beta_\chi/2\le b_R\le\beta_\chi$，$R m_{\rm ax}(b_R)\to\mu\in(0,\infty)$。以下物理格距为 $1/R$。$X_R(U)$ 是全格真空整数净流对实光滑紧支一形式 $U$ 的读数，格键取**精确线积分**。记 $V_R(U)$ 为其方差，设
$$
        a_{2,R}=\frac{1}{2R}\sum_{x\in\mathbb Z^3}x_1^2
             \langle j_2(0)j_2(x)\rangle_{b_R}
$$
其中 $j_2$ 是正向第二坐标的实键流。沿任一给定真空流极限列，由[零动量公式 (8)](heating.md#质量下限和零动量斜率)及[连续真空的正系数](../insertion/maxwell.md#连续真空的正系数)，$a_{2,R}\to a_2\in(0,\infty)$。即使还没有取列，下式对充分大 $R$、所有上述 $U$ 一致，
$$
 \boxed{\quad
     \left|V_R(U)-a_{2,R}\|\operatorname{curl}U\|_2^2\right|
                   \le C\|\nabla\operatorname{curl}U\|_2^2 .
       \quad}                                                         \tag{1}
$$
特别是误差只用旋度的导数。故可给一张慢变表叠上任意方向的纵向快振荡，只要它的旋度仍是慢变的。

## 全频估计

令 $K_{ij}(x)$ 是格点 $0,x$ 出发的两枚正键的整数净流协方差。以键中点作 Fourier 变换，$\widehat K_{ij}(p)$ 的相位用 $x+(e_j-e_i)/2$。由[原格轴核 (1)](../thermal/rate.md#逐距离及谱权)得
$$
           |K_{ij}(x)|\le C(1+|x|)^{-4} e^{-c|x|/R}.
$$
确实异键上它是实流相关的负值。位移充分大时沿绝对值最大的坐标，在两键中间最近的整格平面作反射 Cauchy。两份轴核的距离均为该坐标绝对值加 $O(1)$，法向取绝对值。以 $Rm_{\rm ax}$ 的上下界吸收指数前的多项式。近键和同键直接有常数上界。

零散度给 $\widehat K(p)(\sin(p_i/2))_i=0$，故连续性给 $\widehat K(0)=0$。中点约定下中心反演给偶性。坐标变号与置换使二阶项的对角元形如 $c p_i^2+d\sum_{j\ne i}p_j^2$，非对角元形如 $e p_i p_j$。代入散度得 $c=0,\ e=-d$，定义给 $d=R a_{2,R}$。二阶和四阶导数由上述绝对和分别为 $O(R), O(R^3)$。在整个 $\mathcal B_R=[-\pi R,\pi R]^3$ 上遂有
$$
 \begin{aligned}
   W_R(p)&=R\widehat K(p/R),\qquad
       \|W_R(p)\|\le C|p|^2,\\
   \|W_R(p)-a_{2,R}(|p|^2 I-pp^{\mathsf T})\|&\le C|p|^4 .
 \end{aligned}                                                        \tag{2}
$$

## 键积分的折回项

以 $\widehat U(p)=\int e^{-ip\cdot x}U(x)\,dx$ 记物理变换，$p_k=p+2\pi Rk$，$k\in\mathbb Z^3$。逐键线积分后作 Poisson 求和及格点 Parseval 得
$$
 \begin{aligned}
   V_R(U)&=\int_{\mathcal B_R} B(p)^* W_R(p) B(p)\,
                                              \frac{dp}{(2\pi)^3},\\
   B_i(p)&=\sum_k(-1)^{k_i}\operatorname{sinc}(p_{k,i}/(2R))
                                                    \widehat U_i(p_k),
 \end{aligned}
$$
其中 $\operatorname{sinc}(t)=\sin(t)/t$，零处取一。任一份 $\widehat U(p_k)$ 的纵向分量经此对角乘子变成 $(\sin(p_i/(2R)))_i$ 的倍数，恰被 $W_R$ 消去。因此可全部改为横向投影 $u(p)=\Pi(p)\widehat U(p)$。这是消去快变梯度时使用线积分的理由。

把 $B$ 分成 $k=0$ 的 $B^0$ 和余项 $B^1$。记 $E=\|\nabla\operatorname{curl}U\|_2^2=\int |p|^4 |u(p)|^2\,dp/(2\pi)^3$。由于 $|p_k|\ge cR|k|$ 于 $k\ne0$，Cauchy 及 $\sum_{k\ne0}|k|^{-4}<\infty$ 给
$$
     \|B^1\|_{L^2(\mathcal B_R)}^2\le C R^{-4} E,\qquad
     \|W_R B^0\|_{L^2(\mathcal B_R)}^2\le C E .
$$
因此混合项和 $B^1$ 自配对合计至多 $C R^{-2}E$。$|B^0-u|\le C|p|^2R^{-2}|u|$，同样只损失 $C R^{-2}E$。用 (2) 换掉主乘子损失 $CE$，补回频盒外的二次型至多 $C R^{-2}E$。这证明 (1)。

对 $F\in C_c^\infty$ 取 $U=F(\cdot/L)$，于是
$$
               V_R(U)=L a_{2,R}\|\operatorname{curl}F\|_2^2
                      +O\big(L^{-1}\|\nabla\operatorname{curl}F\|_2^2\big).
                                                                    \tag{3}
$$
若 $F=f e$，$e$ 是任意单位向量，$a$ 为光滑一周期标量函数，$H\ge1$，$t$ 任意，则
$$
 V_R\!\left(a(e\cdot x/H-t) f(x/L)e\right)
 \le L a_{2,R}\|a\|_\infty^2\!\int|\nabla f\times e|^2
                       +O_{a,f}(L/H^2+L^{-1}).                       \tag{4}
$$
这里旋度不微分 $a$，右端误差只需 $a$ 的一阶导数。这两式均不限制 $R,L$ 的相对增长。
