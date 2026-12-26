# 真外圈预测的平移与切口

**研究推导，待复核。** 取三维有限分量单位球面最近邻铁磁，任一平移不变 Gibbs 态，固定有限逆温。用高斯变量切断每一层出边。对产生的预测作一次非线性变换，再平均掉高斯变量，所得函数只读相邻两层真自旋。梯度平方和由原来预测的矩在径向的下降支付，不需要条件协方差矩阵有一致的算子上界。

下文给出一个关于这类环带函数的平移条件。它推出对任意局部测试的平均化估计。[振幅推论](slide.md)将只用同一个二阶平移条件，不需另假设振幅预测的高矩。本文没有证明该平移条件。

## 单层的无条件估计

记 $Q_j=[-j,j]^3\cap\mathbb Z^3$，$S_j=\partial_{\rm in} Q_j$，$\mathcal F_j$ 为从 $S_j$ 起全部外侧的真自旋。固定 $p\ge2$，令实读数 $A\in L^p$ 支在 $Q_{j-1}$，写
$$
 U_j=\mathbb E[A\mid\mathcal F_j],\qquad
 P_j=\|U_j\|_p,\qquad D_j=P_j^p-P_{j+1}^p .
$$
由有限域 Gibbs 性，$U_j$ 只读 $S_j$。记 $E_j$ 为 $S_j$ 到 $S_{j+1}$ 的最近邻键，每键取一枚独立标准 $N$ 维高斯 $Z_{xy}$，与所有真自旋独立。定义
$$
 \begin{aligned}
 Y_{xy}&=\sqrt\beta(s_x+s_y)+Z_{xy},\qquad xy\in E_j,\\
 H_j(Y)&=\mathbb E[A\mid Y],\qquad
 L(u)=\operatorname{sgn}(u)|u|^{p/2},\\
 V_j(s)&=\mathbb E_Z L(H_j(Y)).
 \end{aligned}
$$
$V_j$ 只读 $S_j\cup S_{j+1}$。对实自旋函数记
$\mathcal E(V)=\sum_x\mathbb E|\nabla_{s_x}V|^2$，各梯度取球面切向。则
$$
 \boxed{\quad
  \|V_j\|_2^2\le P_j^p,\qquad
  \mathcal E(V_j)+\|V_j-L(U_{j+1})\|_2^2
                +\|L(U_j)-L(U_{j+1})\|_2^2\le C_p D_j .
       \quad}                                                       \tag{1}
$$

确实，给定 $Y$ 后 $Q_j$ 内外条件独立。给定外自旋时，出边的一项
$\exp(\beta s_x\cdot s_y)$ 与高斯密度中的交叉项相消，仅余两端的线性项和常数。故
$$
  H_j=\mathbb E[U_j\mid Y],\qquad
  U_{j+1}=\mathbb E[H_j\mid\mathcal F_{j+1}] .
$$
首式用给定全部 $\mathcal F_j$ 后 $A$ 与 $Y$ 独立。若 $B=\mathbb E[C\mid\mathcal G]$，则
$$
  \|L(C)-L(B)\|_2^2
        \le C_p(\|C\|_p^p-\|B\|_p^p).
$$
这是标量不等式
$|L(c)-L(b)|^2\le C_p\{|c|^p-|b|^p-p|b|^{p-2}b(c-b)\}$
的积分。标量式由齐次性及 $c=b$ 附近二阶展开得到。用于 $C=H_j$ 及 $C=U_j$、$B=U_{j+1}$，再用 Jensen 得范数项。

每个 $s_x$ 只移动有界条键的 $Y$。在固定真自旋表上，先对高斯平移求导，再以全部键、全部分量的一次 Hermite 函数作 Bessel，得到
$$
  \sum_x|\nabla_{s_x} V_j|^2
  \le C\beta\sum_{e\in E_j}|\mathbb E_Z Z_e L(H_j)|^2
  \le C\beta\,\mathbb E_Z|L(H_j)-L(U_{j+1})|^2 .
$$
最后一项中 $U_{j+1}$ 对 $Z$ 为常数。这证明 (1)。一般 $L^p$ 读数可先截断，用条件收缩和高斯 Bessel 通过极限。

## 一个仅含二阶范数的条件

对整数 $t\ge16$，取 $t\le j<2t$ 上只读 $S_j\cup S_{j+1}$ 的实函数 $V_j$。记 $\tau_y$ 为同时平移全部位置，定义
$$
 \begin{aligned}
   \bar V&=\frac1t\sum_{t\le j<2t}V_j,\\
   B_t^2&=\max_j\|V_j\|_2^2+
      \sum_j\mathcal E(V_j)+
      \sum_{t\le j<2t-1}\|V_{j+1}-V_j\|_2^2 .
 \end{aligned}
$$
平移条件为
$$
 \boxed{\qquad
  \lim_{\eta\downarrow0}\limsup_{t\to\infty}
    \sup_{B_t\le1,\ |y|_\infty\le\eta t}
                \|\tau_y\bar V-\bar V\|_2=0 .
       \qquad}                                                       \tag{2}
$$
可先只测光滑函数，再用定容逼近。不要求固定的幂次模。也可以只在 (1) 产生的表乘确定性标量权后要求 (2)。更强的一个版本是对整个环带上任意 $V$ 要求上式，将 $\bar V$ 换成 $V$，$B_t^2$ 换成 $\|V\|_2^2+t^2\mathcal E(V)$。这确实足够，因为每个位置只进入两张相邻的表。

## 扣除任意小份的近圈预测

若有 (2)，则对每个 $p\ge2,\ \epsilon>0$，可选固定 $0<\eta<1/8$，使所有充分大的 $t$ 及只读 $Q_{\lfloor t/2\rfloor}$ 的 $A$ 都有
$$
 \boxed{\qquad
  P_{2t}\le C_p\left\|\frac1{|Q_h|}\sum_{y\in Q_h}\tau_y A\right\|_p
                   +\epsilon P_{\lfloor t/2\rfloor},
            \qquad h=\lfloor\eta t\rfloor .
      \qquad}                                                        \tag{3}
$$
这也允许任意更小的非负平均窗。给定全部外自旋后才选择测试的对偶问题，在此只留下了未条件化的平移平均。

设 $M=P_{\lfloor t/2\rfloor}>0$。把 $[t,2t)$ 分成 $K$ 个长度相差至多一的整数区间。由望远镜可取一个 $[a,b)$ 使
$P_a^p-P_b^p\le M^p/K$。其上取非负权 $w_j$，和为一，延零后有 $t\max w_j\le C_K,\ t^2\max |w_{j+1}-w_j|\le C_K$，可取三角形权。置 $V=\sum w_j V_j$，用 (1) 得
$$
 \|V-L(U_b)\|_2\le C_p M^{p/2}/\sqrt K,\qquad
 B_t((t w_j V_j)_j)\le C_{K,p}M^{p/2}.
$$
首式利用 $U_b=\mathbb E[H_j\mid\mathcal F_b]$。次式中不带权的相邻差平方由 $C_p(D_j+D_{j+1})$ 支付，权差直接用 $P_j\le M$。由 (2)，先定 $K$ 再选 $\eta$，使 $\|\tau_y V-V\|_2\le M^{p/2}/\sqrt K$ 对 $y\in Q_h$ 一致成立。对 $L(U_b)$ 因此也只付 $C_p M^{p/2}/\sqrt K$。

取 $\phi(v)=\operatorname{sgn}(v)|v|^{2-2/p}$，$p'=p/(p-1)$。由幂差及 Hölder，$W=\phi(L(U_b))$ 满足
$$
    \|\tau_y W-W\|_{p'}\le C_p M^{p-1}/\sqrt K,\qquad
    \|W\|_{p'}=P_b^{p-1}.
$$
差只读 $\mathcal F_{\lfloor t/2\rfloor}$，故与 $A$ 配对至多付 $C_p M^p/\sqrt K$。对 $\mathbb E A W=P_b^p$ 平移 $W$ 并平均，平移不变性给
$$
  P_b^p\le P_b^{p-1}
       \left\||Q_h|^{-1}\sum_{y\in Q_h}\tau_y A\right\|_p
                    +C_p M^p/\sqrt K .
$$
用 Young 不等式并取 $K$ 充分大即得 (3)。$M=0$ 时原式由信息包含关系直接成立。
