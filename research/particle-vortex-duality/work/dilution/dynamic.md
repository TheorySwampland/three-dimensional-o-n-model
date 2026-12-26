# 正平台两端之间的横向放大

**条件定理，研究推导待复核。** 取[谱边问题](edge.md#结论)的 $h>0$ 与 $F(s)=A(s e_1)-hs$。本页假设存在 $a>0$ 及 $1<p<2$ 使
$$
                         F(s)\sim a s^p\qquad(s\downarrow0).
                                                                    \tag{1}
$$
这相当于物理磁压强在平台右端满足 $G((h+\delta)e_1)\sim (p-1)a(\delta/(ap))^{p/(p-1)}$，由一维凸共轭及小参数时最大点趋零即得。两者均是未证输入。将两端间距放大 $D$、横向放大 $D^{1/p}$，得到次阶磁通大偏差，允许全部重叠实窗。

## 变分极限

原坐标写 $x=(x_1,x_\perp)$，单点表为 $0,D e_1$ 上的 $1,-1$。令
$$
        R=D^{1/p},\qquad \varepsilon=R/D,\qquad
                   \lambda=R^2/D,\qquad
        L_D(t,y)=(Dt,R y),\qquad y\in\mathbb R^2 .
$$
对[单点有限部分](../match/part.md#单点减除)的场 $v$，置
$$
   (\rho_D,u_D)=(R^2 v_1,RD v_\perp)\circ L_D,\qquad
        \mathcal C_D(\rho_D,u_D)=\frac{\mathcal I(v)-hD}{\lambda}.
$$
在分布上即把 $v$ 作流的坐标推前，读测试一形式 $(f,g)$ 时用$(D^{-1}f,R^{-1}g)\circ L_D^{-1}$。非定义域取无穷。

当 $D\to\infty$，在强缓增分布空间有
$$
 \boxed{\qquad
   \mathcal C_D \xrightarrow{\ \Gamma\ } \mathcal C,\qquad
   \mathcal C(\rho,u)
       =\int_{\mathbb R\times\mathbb R^2}
              \left(\frac{h|u|^2}{2\rho}+a\rho^p\right)\,dt\,dy .
 \qquad}                                                           \tag{2}
$$
定义域限于 $\rho\ge0$、$\rho,u$ 可积且
$$
     \partial_t\rho+\operatorname{div}_y u
                  =\delta_{(0,0)}-\delta_{(1,0)}.
$$
$\rho=0$ 时要求 $u=0$，此处动能为零。此域内时间投影必为 $\int\rho(t,y)\,dy=\mathbf1_{(0,1)}(t)$。对任何实 Schwartz 一形式 $(f,g)$ 从两边都减去读数 $\langle f,\rho\rangle+\langle g,u\rangle$，仍有同一结论。以上次水平集共同相对紧，极小值收敛。

若 $\mathcal C_D(\rho_D,u_D)\to \mathcal C(\rho,u)<\infty$ 且分布收敛，则在全空间 $\rho_D\to\rho,u_D\to u$ 均为 $L^1$ 强收敛。把两端各自的**原坐标单位球**去掉再延零，$\rho_D$ 还在 $L^p$ 强收敛。

## 紧性和下界

由[有向长度界 (4)](edge.md#余项和有向长度)，$E_D=\mathcal C_D+K/\lambda$ 控制
$$
       \frac h{\varepsilon^2}\int (m_D-\rho_D)
          +\int_{\Omega_D} D^2 F(m_D/R^2),\qquad
       m_D=\sqrt{\rho_D^2+\varepsilon^2|u_D|^2}.
                                                                    \tag{3}
$$
$\Omega_D$ 是两座原坐标单位球外部的换元像。因 $\int \rho_D=1$，有
$$
       \int m_D\le 1+\varepsilon^2 E_D/h,\qquad
       \frac{h}{\varepsilon^2}(m_D-\rho_D)\ge
                 \frac{h|u_D|^2}{m_D+\rho_D} .
$$
右边分母为零时取零。因此 $\|u_D\|_1\le C\sqrt{E_D(1+\varepsilon^2 E_D)}$。任意固定实窗可由这些界吸收，例如取足够大的 $D$ 后读数绝对值至多 $C_{f,g}+\tfrac12 E_D$。因此只须考虑 $E_D$ 有界列。两坐标都是有界总变差的测度，可提取强缓增分布收敛列。确实 Schwartz 有界测试族在趋零连续函数的上确界范数下预紧，对一组稠密测试收敛即可。极限仍满足散度方程。

由 (1)、凸性及 Maxwell 二次下界，有一共同 $c>0$ 使 $F(s)\ge c s^p$ 于全半轴。因此 $f_D=\mathbf1_{\Omega_D} m_D$ 在 $L^p$ 有界。$m_D-\rho_D\to0$ 于 $L^1$。球内也无遗留质量，因[球内超额界](smooth.md#端内的改进估计)及 (4) 的同一吸收给
$$
       \int_{\Omega_D^c}m_D
           \le C D^{-1}(1+\sqrt{\lambda E_D})=o(1).
$$
这里在原坐标把球内 $w$ 的线性项吸收进二次项的一半即可。故 $f_D\rightharpoonup\rho$ 于 $L^p$，$\rho\ge0$。在散度式横向截断再送无穷，得所述时间投影，特别 $\int\rho=1$。于是 $m_D$ 的测度紧，无质量逃到无穷远，$\rho_D$ 同样紧。对远区用上面的动能不等式和 Cauchy，$u_D$ 也紧。

置 $b_D=(m_D+\rho_D)/2$。动能下界测试任意紧支光滑二维向量 $w$，有
$$
    \liminf \frac h{\varepsilon^2}\int(m_D-\rho_D)
                 \ge \int w\cdot du-\frac1{2h}\int |w|^2\rho.
$$
有限左边给 $u$ 在 $L^2(\rho)$ 上的有界线性泛函，取上确界正得 (2) 的动能，$u$ 有可积密度。

给 $0<\eta<a$，取 $\delta>0$ 使 $s\le\delta$ 时 $F(s)\ge(a-\eta)s^p$。按 $f_D\le R^2\delta$ 或反向把 $f_D$ 分成 $f_D^0,f_D^1$。第二部分支撑体积趋零，故弱极限为零。于是
$$
    \int D^2 F(f_D/R^2)
         \ge(a-\eta)\int (f_D^0)^p+c\int(f_D^1)^p.
$$
取下极限再送 $\eta\downarrow0$ 即得余项下界，完成 (2) 的下半。

## 取等时

若极限费用取等，则 (3) 两项分别收敛到对应积分。上式给 $\limsup\int(f_D^1)^p\le(\eta/c)\int\rho^p$ 及 $\limsup\int(f_D^0)^p\le a/(a-\eta)\int\rho^p$。送 $\eta\downarrow0$ 得 $\|f_D\|_p\to\|\rho\|_p$。故 $f_D$ 及由它逐点控制、同一弱极限的 $\mathbf1_{\Omega_D}\rho_D$ 都在 $L^p$ 强收敛。用前节的紧性，$m_D,\rho_D,b_D$ 在全空间 $L^1$ 强收敛。

又 $W_D=u_D/\sqrt{b_D}$ 在 $L^2$ 有界，零分母取零。因 $\sqrt{b_D}\to\sqrt\rho$ 于 $L^2$，任一弱聚点 $W$ 有 $\sqrt\rho W=u$。动能收敛迫使 $\limsup\|W_D\|_2^2\le\int |u|^2/\rho\le\|W\|_2^2$。故 $W_D$ 强收敛，$u_D$ 亦在 $L^1$ 强收敛。

## 从任意有限作用量回到真实点端

先作 (2) 右边的逼近。在 $t<0,t>1$ 把 $(\rho,u)$ 改为静止的 $(\delta_{y=0},0)$，得全时轴无散测度。取平面光滑紧支概率核 $\phi$，以 $\phi_\sigma=\sigma^{-2}\phi(y/\sigma)$ 作空间卷积，再作时间支在 $(-\sigma^p,\sigma^p)$ 的光滑概率卷积。在 $[-2\sigma^p,1+2\sigma^p]$ 两端得到静止的 $(\phi_\sigma,0)$。全区间的作用量至多原值加 $C\sigma^{2-p}$。确实空间卷积对内部两项均由 Jensen 不增，外侧的静止密度每片增加 $a\sigma^{2-2p}\int\phi^p$。扩展至 $[-3\sigma^p,1+3\sigma^p]$ 再作时间卷积，仍由 Jensen 得界。

将这段仿射压进 $[\sigma^p,1-\sigma^p]$。时间伸长因子记为 $b$，$\rho$ 只作复合，$u$ 再除以 $b$。两项积分分别乘 $1/b,b$，均趋一。左端在 $0<t<\sigma^p$ 以
$$
         r(t)=t^{1/p},\qquad
         \rho(t,y)=r(t)^{-2}\phi(y/r(t)),\qquad
             u(t,y)=\rho(t,y)y\, r'(t)/r(t)                        \tag{4}
$$
接到点，右端镜像，横向流反号。连续性方程按流线 $y(t)=r(t)y_0$ 成立。端部作用量$\le C_\phi\int_0^{\sigma^p} [r'(t)^2+r(t)^{2-2p}]dt=O_\phi(\sigma^{2-p})$。这些场在 $\sigma\downarrow0$ 回到原有分布，端段 $\rho,u$ 的 $L^1$ 范数分别为 $O(\sigma^p),O(\sigma)$。

固定这一逼近，只在 $D^{-1}<t<1-D^{-1}$ 作逆坐标变换。中段的密度、横向流均有界可积。动能被积函数
$$
      \frac h{\varepsilon^2}\left(
           \sqrt{\rho^2+\varepsilon^2|u|^2}-\rho\right)
             \le \frac{h|u|^2}{2\rho}
$$
逐点趋于右边，$D^2F(\sqrt{\rho^2+\varepsilon^2|u|^2}/R^2)$ 由 $C(\rho^p+|u|^p)$ 控制。在 (4) 的端段，$t\ge D^{-1}$ 时 $\varepsilon |u|/\rho\le C_\phi$，且 $\rho/R^2$ 有界，故余项由 $C_\phi \rho^p$ 控制。因而上界由控制收敛给出。

在 $x_1=1$ 和 $x_1=D-1$ 处截面的原密度恰为 $\phi$。按[固定圆柱封口](edge.md#上界)的做法将这两片接到真实点，只须将均匀盘换为该密度。原费用及有向长度的改动均为 $O_\phi(1)$，除以 $\lambda\to\infty$ 消失。两份短端在分布坐标中也趋零，取 $\sigma$ 的对角列即得 (2) 的上半。

## 真实磁通

固定 $D$，用[原 GG 单点实验](../match/pointlaw.md#取极限的次序)的 $L\to\infty$ 与 $N\to\infty$，先于各层取规定的偶周期热力学极限。原荷取 $k,-k$，$k/L^2\to1$，原物理坐标除以 $L$ 后趋于 $0,D e_1$。记 $\Pi_{N,L,D}$ 为磁通读数 $Y_L(H)=L^{-3}J_N(H(\,\cdot\,/L))$ 再按 $L_D^{-1}$ 推前的带荷概率律。即读窗 $(f,g)$ 时用
$$
        L^{-3} J_N\left(
           (D^{-1}f,R^{-1}g)\circ L_D^{-1}(\,\cdot\,/L)
                 \right).
$$
则 $\Pi_{N,L,D}$ 在 $N,L\to\infty$ 后再 $D\to\infty$，按速度 $L^3\lambda$ 有强缓增分布上的好大偏差，率为 $\mathcal C-\min\mathcal C$。用任一实 Schwartz 窗 $(f,g)$ 按该速度指数倾斜时，对数矩除以速度趋于
$$
     \max_{\rho,u}\{\langle f,\rho\rangle+\langle g,u\rangle
                               -\mathcal C(\rho,u)\}+\min\mathcal C .
$$
倾斜后概率归一的好率按同样方式减去读数再减极小值。

确实固定 $D$ 仅施加可逆线性空间变换，改速度并在归一前减去与场无关的 $hD$。故由单点实验得全部断言，以 $\mathcal C_D$ 代替 $\mathcal C$。送 $D$ 时，对闭集的近极小列用共同紧性与下界，开集任一点用恢复列，实窗也由同一极值收敛给出。各次上下极限取同一次序。$L^3\lambda$ 是在扣掉首项之后的速度。若改用[逐点乘子](../determinant/absolute.md#结论)后的带荷有限测度并乘 $\exp(L^3 hD)$，其未归一费用恰为 $\mathcal C$，因为固定点的两个常数除以 $\lambda$ 消失。也可对每个有限 $L$ 先取连续单侧真空再送 $L$。

这里强缓增分布上的极限读真实磁通，前面的 $L^1,L^p$ 强收敛只用于连续变分场。两类结论的拓扑不同。
