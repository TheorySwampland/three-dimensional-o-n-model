# 用反向实场限制两窗的第一零点

**研究推导，待复核。** 有限零场铁磁球面图，任意整数 $N\ge2$，允许各点有确定的不同半径。用[两个磁窗](../frame/product.md#有限图不等式)的记号，取 $f,w\ge0$ 和 $z=X+\mathrm iY$。写
$$
 \begin{aligned}
  Z(p,q)&=\langle e^{z_p+\bar z_q}\rangle,\qquad F(p,q)=\log Z(p,q)
                                                \quad(p,q\ge0),\\
  G(f,w)&=\langle z_f\bar z_w\rangle=L>0,\qquad V_f=G(f,f),\\
  B(f,g;h,k)&=\tfrac12\{G(f,h)G(g,k)+G(f,k)G(g,h)
                                  -\langle z_f z_g\bar z_h\bar z_k\rangle\},\\
  M&=B(f,f;w,w),\quad D_f=B(f,f;f,f),\quad
  R_f=B(f,f;f,w),\quad R_w=B(f,w;w,w)=L d_{f|w}.
 \end{aligned}
$$

## 结论

令 $\omega$ 为 $u\mapsto Z(u f/L,w)$ 的最大零点模倒数，无零点时取零。存在绝对常数 $C$ 使
$$
 \boxed{\qquad
   0\le \frac{M}{L^2}\le\omega\le
        \frac{C}{\log(2+1/E)},\qquad
        E=\frac{\sqrt{D_f}\,R_w}{L^3}
          =\sqrt{\Delta_f}\frac{V_f d_{f|w}}{L^2},
          \qquad \Delta_f=\frac{D_f}{V_f^2}.
 \qquad}                                                           \tag{1}
$$
$E=0$ 时按连续延拓取值。因而任意 $j\ge2$ 有
$$
 0\le 1-\frac{\langle z_f^j\bar z_w^j\rangle}{j!\,L^j}
       \le \binom j2\frac{C}{\log(2+1/E)} .                        \tag{2}
$$
这是[三、四分量的幂界](../frame/product.md#有限图不等式)在一般分量的对数替代。保留了 $\sqrt{\Delta_f}$，特别是 $V_f d_{f|w}/L^2$ 有界、$\Delta_f\to0$ 就够。固定支撑的窗也可在零场有限图的局部极限中使用。

[D’Ambrosio 的推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v2#page=2) 在非负块窗的零场四阶给 $D_f\ge0$，给块自旋加非负各向同性二次倾斜后仍适用，可接 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 的假设。这里要处理两个方向独立的荷源，并要在一个反向实场上给配分下界。下文分别使用[两荷稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)和[实角与虚角下界](../../../../phase-diagram/work/rootwave/phasefield.md#结论)，不要求两个正交轴的平方负关联。

## 正源上的乘积分解

令 $u,v\ge0$。有
$$
 \begin{aligned}
  0\le T(u,v)
    &:= F(w,w)+uv V_f+F(uf,w)+F(vf,w)-F(w+uf,w+vf)\\
    &\le (u+v)R_w+2uv B(f,w;f,w)
                  +(u v^2+u^2v)R_f+\tfrac12 u^2 v^2 D_f .        \tag{3}
 \end{aligned}
$$
右端合并了四个插入位置。只用上界时允许将 $B(f,w;f,w)$ 取绝对值。

先固定 $q\ge0$，定义
$$
        I(q)= F(w,q)+F(uf,q)-F(w+uf,q).
$$
由配平 $F(0,q)=0$，故 $I(q)$ 为 $-F_{p_f p_w}$ 在 $p=a f+b w$，$0\le a\le u,\ 0\le b\le1$ 上的积分。被积式非负，在这两个变量上都不增，见[一元留数 (3)](../frame/slope.md#一元留数的两次用法)及交换 $f,w$。零点值由配平给出。因此
$$
        0\le I(q)\le u B(f,w;q,q).
$$
同理 $0\le F(w,w)+F(vf,w)-F(w,w+vf)\le v R_w$。

最后比较 $F(uf,w+vf)$ 与 $F(uf,w)+uvV_f$。对 $q=w+t f$，考察 $H(a)=F_{q_f}(a f,q)$。由同一[留数分解](../frame/slope.md#一元留数的两次用法)，在每个稳定多项式逼近上
$$
    H(a)=b a+\sum_l c_l\left(\frac{1}{\lambda_l}
                            -\frac{1}{\lambda_l+a}\right),
            \qquad b,c_l\ge0,\quad\lambda_l>0.
$$
这里用 $H(0)=0$。故 $-H''(a)$ 在非负轴上非负且不增。取逼近极限，$H'(0)=V_f$，$-H''(0)=2 B(f,f;q,f)$，从而
$$
   0\le uV_f-H(u)\le u^2(R_f+tD_f).
$$
在 $0\le t\le v$ 上积分，与前两项相加并取 $q=w+vf$ 即为 (3)。

## 调整两窗单位

对任意非负对 $h,k$，$B(\cdot,\cdot;h,k)$ 是[半正定二次型](../traceaxis/exchange.md#正交亏损的符号)。交换两对也成立，故
$$
           R_f^2\le D_f M,\qquad |B(f,w;f,w)|\le\sqrt{R_f R_w}.
$$
对 $Z(u f/L,w)$ 用[倒根的平方和](../frame/slope.md#保留最大倒根)得
$$
                \omega^2\le M/L^2\le\omega\le1 .
$$
同一结论也可在稳定逼近上先用倒根一次和、平方和，再以紧集收敛取极限。$M=0$ 可略去。$M>0$ 时由[斜率界 (1)](../frame/slope.md#结论)及其交换式得 $R_w,R_f>0$，故 $D_f>0$。

将两窗换为 $\alpha f,w/(\alpha L)$。$M/L^2,\omega,E$ 均不变，可取 $\alpha^4=R_w/(L^3\sqrt{D_f})$。以下用新单位，
$$
        L=1,\qquad \sqrt{D_f}=R_w=\epsilon:=\sqrt E,\qquad
        R_f,\ |B(f,w;f,w)|\le\epsilon .
$$
若 $\epsilon>1$，(1) 已成立。否则 (3) 给
$$
           0\le T(u,v)\le C\epsilon(1+u+v)^4.                      \tag{4}
$$
这一步不涉及可能很大的 $V_f$ 和 $G(w,w)$ 的上界。

## 沿角比较到反向实场

记 $\Psi(u)=Z(uf,w)$，满足 $\Psi(-r)=0$ 的最小正 $r$ 为 $1/\omega\ge1$。$\Psi$ 在非负轴满足 $1\le\Psi(u)\le e^u$，由系数非负及对数凹性。对复数 $\zeta$ 取 $u=r e^\zeta,\ v=r e^{-\zeta}$，置
$$
       A(\zeta)=\frac{Z(w+uf,w+vf)}{Z(w,w)e^{r^2 V_f}},
               \qquad P(\zeta)=\Psi(u)\Psi(v).
$$
两者均为整函数。在 $|x|\le1$ 的实轴上有
$$
      1\le P(x)\le e^{2r\cosh 1},\qquad
             e^{-K}P(x)\le A(x)\le P(x),\qquad
                      K=C\epsilon(1+r)^4,                         \tag{5}
$$
其中常数来自 (4)。在整条竖带 $|\Re\zeta|\le1$ 上，由 $Z$ 的系数非负，$|A(x+\mathrm i y)|\le A(x)$，$P$ 也如此。这里除掉的 $e^{r^2 V_f}$ 沿整条带保持不变。

若 $K\ge1$，已有 $\epsilon\ge e^{-C' r}$。以下设 $K<1$。在矩形 $|x|\le1,\ 0\le y\le2\pi$ 上取
$$
       h(x,y)=\cos(\pi x/2)
           \frac{\sinh(\pi(2\pi-y)/2)}{\sinh(\pi^2)}.
$$
它调和，在底边至多为一，其余三边为零。对 $\log|A-P|$ 用次调和极大值原理，底边用 (5) 中的 $1-e^{-K}\le K$，得
$$
      |A(\mathrm i\pi)|=|(A-P)(\mathrm i\pi)|
           \le 2 e^{2r\cosh 1}K^\kappa,\qquad
                \kappa=h(0,\pi)=\frac1{2\cosh(\pi^2/2)}>0 .       \tag{6}
$$

另一方面，$A(0)$ 对应实场 $2w X+2r f X$，将第二批场腿转过实角 $\pi$ 得 $A(\mathrm i\pi)$，转过纯虚角 $-\mathrm i$ 得 $A(-1)=A(1)$，场腿重合也允许。令 $a$ 在第二批腿为一、第一批腿为零。对这两次转动用[同一个二次型 $Q$ 的两侧界 (1)](../../../../phase-diagram/work/rootwave/phasefield.md#结论)，
$$
    \log\frac{A(0)}{A(\mathrm i\pi)}
             \le \tfrac12\pi^2 Q(a)
             \le \pi^2\log\frac{A(1)}{A(0)} .
$$
所以 $A(\mathrm i\pi)\ge e^{-C' r}$，这里由 (5) 有 $A(0)\ge e^{-1}$。代入 (6) 得 $K\ge e^{-C''r}$，进而 $\epsilon\ge e^{-C'''r}$。由 $E=\epsilon^2$ 得到 (1)。沿固定窗的局部极限只须用紧集一致收敛及 Hurwitz 处理第一零点。最后由[同一对窗的无碰撞概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)得 (2)。
