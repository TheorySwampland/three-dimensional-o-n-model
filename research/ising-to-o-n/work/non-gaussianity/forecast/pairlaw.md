# 两窗的第一零点与两个单腿亏损的乘积

**研究推导，待复核。** 这是[两窗根谱](../harmonic/bilateral.md#结论)中第一零点幂界的一份直接证明，沿用[反向实场](../axispair/angle.md#结论)中的两个窗和[两源行列式](../harmonic/aperture.md)。实角绕到反向场以前，两个主块的第一零点会使对数在短弧上产生可见变化。用两个单腿亏损控制交叉块的加权平方和，可以把上述对数界改成幂界。

## 结论

任意零场有限铁磁球面图，固定整数 $N\ge2$，允许逐点有确定的不同半径。用[两窗的记号](../axispair/angle.md)，$z=X+\mathrm i Y$，$f,w$ 为非负实窗，
$$
 \begin{aligned}
       Z(p,q)&=\langle e^{z_p+\bar z_q}\rangle,\qquad
        F(p,q)=\log Z(p,q)\quad(p,q\ge0),\\
       G(f,w)&=\langle z_f\bar z_w\rangle=L>0,\qquad V_f=G(f,f),\\
      B(f,g;h,k)&=\tfrac12\{G(f,h)G(g,k)+G(f,k)G(g,h)
                            -\langle z_f z_g\bar z_h\bar z_k\rangle\},\\
      M&=B(f,f;w,w),\quad D_f=B(f,f;f,f),\\
      R_f&=B(f,f;f,w),\qquad R_w=B(f,w;w,w).
 \end{aligned}
$$
以 $\omega$ 表 $Z(u f/L,w)$ 的最大倒根模，空表取零。则有数值常数 $C$ 使
$$
 \boxed{\qquad
       (M/L^2)^8\le\omega^8
                  \le C\,R_f R_w/L^4 .
       \qquad}                                                       \tag{1}
$$
从而
$$
 \boxed{\qquad
    M/L^2\le\omega\le C
         \min\left\{\left(\frac{\sqrt{D_f}R_w}{L^3}\right)^{2/15},
                   \left(\frac{\sqrt{D_fD_w}}{L^2}\right)^{1/7}
              \right\}.
       \qquad}                                                       \tag{2}
$$
同样可交换 $f,w$。特别 $M/L^2$ 的幂界可乘 $\binom j2$ 控制任意整数 $j\ge2$ 时 $1-\langle z_f^j\bar z_w^j\rangle/(j!\,L^j)$，见[不重号抽取](../duplicate/interpolate.md#同一对窗的无碰撞概率)。有限支撑窗也适用于零场有限图的局部极限。

由[正交亏损的符号](../traceaxis/exchange.md#正交亏损的符号)及[两窗的根表](../frame/response.md#根表)，
$$
      R_f^2\le D_f M,\qquad R_w^2\le D_w M,\qquad
                      \omega^2\le M/L^2\le\omega\le1 .
$$
这给 (1) 的首个不等式及由 (1) 推出 (2) 的计算。下文令 $L=1$。若 $\omega>0$ 则 $R_f,R_w>0$，可用[两窗斜率 (7)](../frame/slope.md#保留最大倒根)分别取两种次序。将 $f,w$ 换为 $\alpha f,w/\alpha$ 不改变 $\omega,M,R_fR_w$。故可以并且始终取
$$
          q=\sqrt{R_fR_w},\qquad R_w=q/\omega,\qquad R_f=q\omega .
                                                                    \tag{3}
$$
只须在 $q\le c\,\omega^4$ 导出矛盾，这里的 $c$ 是充分小的数值常数。

## 两个相反符号的方向

先在[两种荷源的实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上计算。用 $Z_n$ 表逼近，取交换两类源对称的版本，常数项为一、系数非负。实变量 $u,-v$ 上，
$$
                P_n(u,v)=Z_n(w+u f,w+v f)/Z_n(w,w)
$$
实稳定。由[两方向行列式表示](../largefield/gauss.md#两个正方向之间的矩阵)有
$$
   P_n(u,v)=\det\left[
       I+\begin{pmatrix} A&C\\ C^\top&-B_0\end{pmatrix}
                  \begin{pmatrix}uI&0\\0&-vI\end{pmatrix}\right],
                    \quad A,B_0\succeq0.                            \tag{4}
$$
具体地，将 $\det(H+uP-vQ)/\det H$ 中 $P,Q\succeq0$ 的平方根并排放成 $U$，括号中的第一个块阵即 $U^\top H^{-1}U$。两个主块的符号来自 $P_n(u,0),P_n(0,v)$ 的根均为负，它们的谱相同，允许补零。所有矩阵都依赖 $n$。

记 $b_n=\|A\|=\|B_0\|$，这里用算子范数。沿子列有
$$
   b_n\longrightarrow b,\qquad
   \omega-R_w\le b\le\omega,\qquad\limsup_n\operatorname{tr}A\le1.
                                                                    \tag{5}
$$
事实上在固定第二源 $w$ 时，另取一次[定号表示](../axispair/spike.md#由同轴恢复两轴)，写
$Z_n(u f+t w,w)=\det(I+uD+tE)$，$D,E\succeq0$。
由最近根的收敛，$\|D\|\to\omega$，且 $\operatorname{tr}D\to1$。$A$ 的非零谱为 $D^{1/2}(I+E)^{-1}D^{1/2}$ 的非零谱。从 $D$ 减去这张矩阵所得的正半定差，其迹至多 $\operatorname{tr}DE\to R_w$，末步取混合对数系数。这就得到 (5)，特别 $b\ge\omega/2$。

## 只给穿过主块的交叉项付费

以下上界不涉及 $V_f$。断言
$$
 \boxed{\quad
      \limsup_n\left\{\operatorname{tr}(ACC^\top)
                       +\operatorname{tr}(B_0 C^\top C)\right\}
                 \lesssim \omega^2 R_w+R_f=2q\omega .
       \quad}                                                       \tag{6}
$$
令 $H(u)=F_{q_f}(w+u f,w)$，下标 $q_f$ 表第二荷源沿 $f$ 的导数，与 (3) 的标量 $q$ 无关。对于 $u\ge0$，
$$
  0\le 1+u V_f-H(u)
       \le B(w+u f,w+u f;w,f)
       \le(\sqrt{R_w}+u\sqrt{R_f})^2 .                              \tag{7}
$$
确实将[正源乘积证明中的留数式](../axispair/angle.md#正源上的乘积分解)用于
$F_{q_f}(a(w+u f),w)$。它在 $a=0$ 为零，一阶导数为 $1+u V_f$，负的二阶导数在 $a\ge0$ 非负且不增，在零处为 $2 B(w+u f,w+u f;w,f)$。积分至 $a=1$，再在前一对用 Cauchy 即得。

由 (4)，
$$
  H_n(u)=\partial_v\log P_n(u,0)
        =\operatorname{tr}B_0+
               u\operatorname{tr}\big[(I+u A)^{-1}CC^\top\big]
                 \longrightarrow H(u).
$$
对 $s=1/\omega$ 取 $2H_n(s/2)-H_n(s)-H_n(0)$，右端是
$$
       \frac{s^2}2\operatorname{tr}
          \big[A(I+s A/2)^{-1}(I+s A)^{-1}CC^\top\big] .
$$
由 (5)，充分大的 $n$ 下这至少是 $c_1 s^2\operatorname{tr}(ACC^\top)$。由 (7) 其极限至多 $C(R_w+s^2 R_f)$。反过来对 $u$ 取导、沿 $v$ 取二差即得 (6)。

## 固定半径上的斜率

给定 $r>0$，取 $u v=r^2$，则 (4) 通过块对角相似变换可写成
$$
     P_n(u,v)=\det
        \begin{pmatrix}
          I+u A&r C\\ -r C^\top&I+v B_0
        \end{pmatrix}.
                                                                    \tag{8}
$$
只在算右端时视 $r$ 为固定参数。若 $u,v$ 为正实数，则矩阵实部即 Hermite 部至少为 $I$，所以逆阵算子范数至多为一。这时右端对 $u,v$ 的对数偏导绝对值分别至多 $\operatorname{tr}A,\operatorname{tr}B_0$。沿 $u=r e^x,v=r e^{-x}$ 在 $0\le x\le1$ 上积分、取极限，得到
$$
  \log\frac{Z(w+r e f,w+r e^{-1} f)}
               {Z(w+r f,w+r f)}\lesssim r .
$$

令 $\Phi(\theta)=\log Z(w+r e^{\mathrm i\theta} f,w+r e^{-\mathrm i\theta} f)$，这是实场配分的实对数。按[同一实角和虚角的曲率](../../../../phase-diagram/work/rootwave/phasefield.md#结论)，
$$
       \Phi(0)-\Phi(\theta)\le C r\theta^2
                                  \qquad(0\le\theta\le\pi).
$$
这两批场腿可分别接入同一点。结合[实角二阶式 (6)](../axispair/spike.md#实角二阶导数)，$-\Phi''(\theta)\le C' r$。由于 $\Phi'(0)=0$，积分得
$$
            \Phi(\pi-\delta)-\Phi(\pi)\le C'' r\delta
                                \qquad(0<\delta\le1).               \tag{9}
$$

## 第一零点产生的变化

取小数值 $c_2>0$，令
$$
                \delta=c_2 b,\qquad r=(1-\delta)/b .
$$
据 (5)，对充分大的 $n$ 有 $r b_n\le1-\delta/2$。以下对 $|u|=|v|=r,\ uv=r^2$ 运算，置
$$
        X=(I+uA)^{-1},\qquad Y=(I+vB_0)^{-1}.
$$
由 (8) 的 Schur 补，
$$
    P_n(u,v)=\det(I+u A)\det(I+v B_0)
                            \det(I+r^2 X C Y C^\top).
$$
最后一个因子只比较它与**不随角度变动**的 $\det(I+r^2 CC^\top)$ 之比。先消去 $X$，
$$
 \frac{\det(I+r^2 X C Y C^\top)}{\det(I+r^2 C Y C^\top)}
    =\det\big[I+r^2 (X-I)C
                 (Y^{-1}+r^2 C^\top C)^{-1}C^\top\big].
$$
由 $\Re(Y^{-1}+r^2 C^\top C)\succeq(\delta/2) I$，逆阵范数至多 $2/\delta$，同样 $\|X\|\le 2/\delta$。用 $X-I=-u X A$，将两个 $A^{1/2}$ 分到 $C$ 及 $C^\top$ 一侧，并在行列式内循环移位，所得单位阵的增量的迹范数至多
$$
                    4r^3\delta^{-2}\operatorname{tr}(A CC^\top).
$$
再换边消去 $Y$，只须将最后的迹换成 $\operatorname{tr}(B_0 C^\top C)$。由 (6) 两次费用合计的上极限至多 $C c_2^{-2} q/\omega^4$。先固定 $c_2$，再取 (3) 后的 $c$ 充分小，使之任意小。迹范数小于 $1/2$ 时对数模的绝对值至多为其两倍，故这两个替换的对数模误差可以统一压到 $1/20$。

另一方面，对 $A$ 与 $B_0$ 的每个本征值 $\alpha$，从角 $\pi$ 改到 $\pi-\delta$，对数模均增加或不变。两张表各取一个 $b_n$，合计增量趋向
$$
       \log\left(1+\frac{2(1-\delta)(1-\cos\delta)}{\delta^2}\right)
                         \ge 1/2
$$
对充分小的 $c_2$ 成立。于是 $\Phi(\pi-\delta)-\Phi(\pi)\ge 1/2-1/10$，与 (9) 的上界 $C'' c_2$ 矛盾。这里先将 $c_2$ 取到足够小，再按前段固定 $c$，不读图或窗。由此完成 (1)。
