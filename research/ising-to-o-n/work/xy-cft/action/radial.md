# 截锥模平移给出的质量传播速度

**研究推导，待复核。** 取三维自由 XY 的一个磁场极限，使用[截锥与楔形的共同谱](../coboundary/order.md)的假设与记号。这里的质量是物理平移的 Casimir 平方根，半径来自全词截锥的模群。本页使用区域包含和楔形推进，不要求截锥模群本身有几何作用。没有假定质量与半径对易。

## 结论

坐标取 $u=t+x,\ v=t-x,\ y=x_2$。记 $T_u(a)=e^{iaP_u}$，其余平移同样。令
$$
   W=\{u>0,\ v<0\},\qquad
   F_d=\{0<u<d,\ v<-y^2/(d-u)\}\quad(d>0).
$$
以 $E_W,E_d$ 表全词实空间，$V_t=\delta_W^{-it/(2\pi)}$ 实现 $(u,v)\mapsto(e^t u,e^{-t}v)$。非负生成元 $Q$ 给出
$$
       E_d=e^{-iQ/d}E_W,\qquad V_t Q V_{-t}=e^{-t}Q .
$$
在 $P_v>0$ 部分有[共同谱 (4)](../coboundary/order.md#只留下质量方向的压缩测度)
$$
       Q=P_v(Y^2+Z),\qquad
       \mathsf M^2=4P_v P_u-P_y^2,\qquad R=\sqrt Z .
$$
这里 $Y$ 是保持光面 $u=0$ 的零向旋转生成元除以 $2P_v$，$Z,\mathsf M^2$ 均非负。以 $\mathbf1_I(A)$ 表自伴 $A$ 的谱投影。对 $r>b\ge0$，$|t|<r-b$，有
$$
 \boxed{\begin{aligned}
   \mathbf1_{[r,\infty)}(\sqrt Q)\cos(2t\sqrt{P_u})\,
                    \mathbf1_{[0,b]}(\sqrt Q)&=0,\\
   \mathbf1_{[r,\infty)}(R)\cos(t\mathsf M)\,
                    \mathbf1_{[0,b]}(R)&=0 .
 \end{aligned}}                                                     \tag{1}
$$
第一式在整个磁空间成立，第二式只用 $P_v>0$。两式都可取伴随，故也控制反向传播。

## 楔带中点

对 $0<a<d$，有
$$
               T_u(a)F_{d-a}\subset F_d .
$$
这是保持同一锥尖，只把截面从 $u=0$ 移到 $u=a$。故
$$
                  L=e^{iQ/d}T_u(a)e^{-iQ/(d-a)}
$$
把 $E_W$ 送进自身。由 Tomita 算子 $S=J\delta_W^{1/2}$ 的定义，在 $\operatorname{Dom}S=E_W+i E_W$ 上有 $SL=LS$。于是 $V_z L V_{-z}$ 在 $0\le\Im z\le\pi$ 的弱解析延拓范数至多一。具体地，先取两端向量在 $\log\delta_W$ 的有界谱段上，在实轴和上边分别用 $L$、$J L J$ 的范数。上边等式来自 $\delta_W^{1/2} L=J L J\delta_W^{1/2}$。用三线定理再以稠密性延拓即得。

实轴上 $V_t L V_{-t}$ 等于
$$
     e^{i e^{-t}Q/d}\ e^{i a e^t P_u}\ e^{-i e^{-t}Q/(d-a)} .
$$
右式夹在 $Q$ 有界谱向量间亦能延至该带，中间一项在带内为收缩。两延拓在实轴相同，故在带中点相同。得到
$$
         \boxed{\qquad
            \| e^{Q/d} e^{-aP_u} e^{-Q/(d-a)}\|\le1 .
         \qquad}                                                    \tag{2}
$$
确实先由任意左侧谱截断验证值域包含在 $e^{Q/d}$ 的定义域，再以闭性去掉右侧谱截断。这也可写为
$\|e^{\lambda Q/(1+a\lambda)}e^{-aP_u} e^{-\lambda Q}\|\le1$，
$\lambda>0$。

在 (2) 两侧用 $\sqrt Q$ 的两个谱投影，
$$
 \left\|\mathbf1_{[r,\infty)}(\sqrt Q)e^{-aP_u}
                          \mathbf1_{[0,b]}(\sqrt Q)\right\|
             \le \exp\{-r^2/d+b^2/(d-a)\}.
$$
取 $d=ar/(r-b)$，$b=0$ 时取右极限，即得
$$
 \left\|\mathbf1_{[r,\infty)}(\sqrt Q)e^{-aP_u}
                   \mathbf1_{[0,b]}(\sqrt Q)\right\|
                    \le \exp\{-(r-b)^2/a\}.                         \tag{3}
$$

## 热核的支撑结论

这里给出 (3) 到 (1) 第一式的细节。对非负自伴 $H$，若两个单位向量满足
$$
 |\langle w,e^{-sH}\xi\rangle|\le e^{-l^2/(4s)}\qquad(s>0,\ l>0),
$$
则 $f(t)=\langle w,\cos(t\sqrt H)\xi\rangle$ 在 $|t|<l$ 消失。事实上 $G(z)=\langle w,e^{-H/(4z)}\xi\rangle$ 在右半平面全纯有界。用第一及第四象限的 Phragmén–Lindelöf 原理于 $e^{l^2z}G(z)$，实正轴与虚轴上的模至多一，在原点的上极限也至多一，增长阶至多一，得
$$
                   |G(z)|\le e^{-l^2\Re z}.
$$
高斯的 Fourier 公式与解析延拓给
$$
    \int_0^\infty e^{-zx}\frac{f(\sqrt x)}{\sqrt x}\,dx
                          =\sqrt{\pi/z}\,G(z).
$$
在 $z=\lambda+i\tau$ 上用 Fourier 反演同 $\varphi\in C_c^\infty(0,l^2)$ 配对。若支撑上端为 $b_0<l^2$，则 $e^{\lambda x}\varphi(x)$ 的 Fourier 变换 $L^1$ 范数至多为 $C_\varphi(1+\lambda^2)e^{\lambda b_0}$，故配对为零，取 $\lambda\to\infty$ 即得。由 $f$ 连续且偶，得到所称支撑结论。取 $H=4P_u$ 即证 (1) 第一式。

## 去掉横向坐标

在 $P_v>0$ 的空间上可以写成
$$
   L^2(\mathbb R_+,dp/p)\otimes L^2(\mathbb R,dk)\otimes\mathcal K
$$
使 $P_v=p,\ P_y=k,\ Y=-i\partial_k$，$\mathsf M^2$ 与 $Z$ 只在 $\mathcal K$ 上作用。事实上 $\log P_v$ 和 $V_t$ 构成一对 Weyl 算子，$P_y,Y$ 构成另一对，两对互相强对易，见[稳定截锥的变换](../coboundary/order.md#稳定截锥的变换)。两对分别用带重数的 Stone–von Neumann 定理即得。这两对均同 $Z$ 和 $\mathsf M^2$ 强对易，后者由平移谱与 Lorentz 不变性。因此它们的谱投影作用于重数空间。这里未把 $\mathcal K$ 限为一次空间。

作横向 Fourier 使 $Y=y$。在 (1) 第一式中取 $\sqrt Q$ 的两阈值分别为 $\sqrt p\,r,\sqrt p\,b$，时间取 $\sqrt p\,t$，便有
$$
 \begin{split}
 \mathbf1_{[r,\infty)}(\sqrt{Y^2+Z})\,
       \cos(t\sqrt{P_y^2+\mathsf M^2})\,
             \mathbf1_{[0,b]}(\sqrt{Y^2+Z})=0 \qquad (|t|<r-b).
 \end{split}                                                        \tag{4}
$$
为严谨，先对第一式中有理数阈值及有理时间同时取几乎处处的 $p$，然后在一处这样的 $p$ 由放宽阈值及强连续性得到上述代入。

给定 $|t|<r-b$，取 $b'>b$ 且 $|t|<r-b'$。在 (4) 中用 $b'$。左侧再投到 $R\ge r$，右侧取向量 $\varphi(y)\xi$，其中 $\xi$ 在 $R\le b$，$\varphi$ 光滑、积分非零且支在 $y^2<(b')^2-b^2$ 中。回到 $k$ 坐标，得
$$
       \widehat\varphi(k)\,
          \mathbf1_{[r,\infty)}(R)
                 \cos(t\sqrt{k^2+\mathsf M^2})\xi=0
$$
对几乎每个 $k$ 成立。左端是连续向量函数，取 $k=0$ 即得 (1) 第二式。这里没有把窄横向支撑和窄动量支撑同时加到输入向量。

## 乘以径向相位

另有一个带最佳常数的推论。令 $f$ 在非负半轴为实 Lipschitz 函数，常数 $L$，可无界。对每个 $\xi\in\operatorname{Dom}\mathsf M$，$e^{i\lambda f(R)}\xi$ 仍在此域中，并有
$$
 \boxed{\qquad
 \|\mathsf M e^{i\lambda f(R)}\xi\|^2
    =\|\mathsf M\xi\|^2+\lambda a_f[\xi]
                     +\lambda^2\langle \xi,C_f\xi\rangle ,
       \qquad 0\le C_f\le L^2 I .
 \qquad}                                                           \tag{5}
$$
其中 $C_f$ 与 $R$ 强对易，$|a_f[\xi]|\le 2\|\mathsf M\xi\|\sqrt{\langle\xi,C_f\xi\rangle}$。用 $f(r)=r$ 时，若极限另有旋转、伸缩协变，$C_f$ 还与伸缩对易。

取 $U_\lambda=e^{i\lambda f(R)}$，$D_t=\cos(t\mathsf M)$。由 (1)，实参数函数
$$
               \langle U_\lambda\eta,D_t U_\lambda\xi\rangle
$$
的分布 Fourier 支撑在 $[-L|t|,L|t|]$。确实把 $R$ 的谱先截到紧区间，再切成间距至多 $\epsilon$ 的半开段，每段用一个代表值代入 $f$。相隔超过 $|t|$ 的两段间矩阵元为零，故全部频率都在放宽 $2L\epsilon$ 后的区间。实轴上一致有界，先去掉网格再放开截断即可。由带限函数的 Bernstein 不等式，各阶导数上界为
$(L|t|)^n\|\eta\|\|\xi\|$。这里一阶的最佳常数也可直接在带宽 $h>0$ 上用
$$
      F'(s)=\frac{4h}{\pi^2}\sum_{j\in\mathbb Z}
            \frac{(-1)^j}{(2j+1)^2}
            F\left(s+\frac{(2j+1)\pi}{2h}\right).
$$
对单一频率是区间 $[-\pi/2,\pi/2]$ 上线性函数的奇次正弦级数。用于上述有限阶梯近似取稍大带宽，系数绝对值和恰为 $h$。各阶迭代后按分布极限保留导数上界。

令 $H_t=2(1-D_t)/t^2$。函数 $F_t(\lambda)=\langle U_\lambda\xi,H_t U_\lambda\xi\rangle$ 非负，二、三阶导数分别至多为 $2L^2\|\xi\|^2$ 和 $2|t|L^3\|\xi\|^2$。对二阶 Taylor 上界取最小值，得
$$
         \sqrt{F_t(\lambda)}
                   \le\sqrt{F_t(0)}+L|\lambda|\|\xi\| .
$$
谱定理及 Fatou 引理给出定义域保持，再用支配收敛得 $F_t(\lambda)$ 逐点趋于 (5) 左端。三阶导数界使极限为二次多项式，非负性和二阶上界经极化给出 (5) 的全部系数界。若 $L=0$ 直接取常数多项式。

对另一个实 Lipschitz 函数 $g$，同一证明给
$\|\mathsf M e^{i\lambda f(R)+i\mu g(R)}\xi\|^2$
是 $(\lambda,\mu)$ 的总次至多二的多项式。事实上先对每个参数插值，再看所有过原点的直线即可。因此 $\lambda^2$ 项不随 $\mu$ 变，说明 $C_f$ 与 $e^{i\mu R}$ 对易。伸缩按比例作用于 $R$，对 $\mathsf M$ 按相反比例，故 $f(r)=r$ 时 $\lambda^2$ 项不变。

(5) 只给出了速度的上界。即使在抽象的一次径向模型中，将半径换为其固定小于一的正倍数也仍满足单位传播上界。尚须进一步利用全词磁代数，才能把这项控制接到[一枚热向量的截锥判据](../coboundary/heat.md)。
