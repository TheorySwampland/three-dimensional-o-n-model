# 紧贴一张真实边界的半柱首层

本页把相邻配平差的上界和[一格位移的下界](exchange.md)用到同一份条件概率中。参考是保持原来横截面和全部最近邻作用的半柱，给定它旁边的**一张真实层**。不需要在[单层自耦合的先验](../center-plane/susceptibility.md)上假设任意外场的协方差界。

## 一　参考概率与观测

取[换尾](exchange.md)的归一转移、$p_i=a_i d_i$、$R_i$、$H_i=R_i-V_0$，$1\le i<L$。记 $p=p_i$，$X=X_i,Y=X_{i+1}$，给定 $X=x$ 后 $Y$ 的原条件律和一份参考条件律分别为
$$
   \nu_x^+(dy)=\frac{T(x,y)a_{i+1}(y)}{a_i(x)}d\sigma(y),\qquad
   \nu_x(dy)=\frac{T(x,y)d_i(y)}{d_{i+1}(x)}d\sigma(y).
$$
从首层 $y$ 向外走到自由端，两份长度分别是 $L-i-1$ 与 $L+i$。两种条件律都按**原柱**的 $p(dx)$ 平均。记
$$
    b_i=p_i\log(d_i/d_{i+1}),\qquad
    s_{i+1}=S_T(p_i,p_{i+1}).
$$
由[从中心读同一权重 (3)](../center-time/reverse.md#同一对路径的两个相对熵)有 $b_i\le V_0$。

在单位球面模型中用高斯通道 $W(y,dz)=\mathcal N(\sqrt\beta y,I)(dz)$，定义
$$
 \begin{gathered}
    \mu_x=\nu_x W,\qquad
    r_x=\frac{d(\nu_x^+ W)}{d\mu_x},\qquad
    f_x(y)=\int r_x(z) W(y,dz).
 \end{gathered}
$$
两函数都正，分别对 $\mu_x,\nu_x$ 积分为一。令
$\operatorname{Ent}_m(g)=m(g\log g)-m(g)\log m(g)$，写
$$
    D_{\rm obs}=\int\operatorname{Ent}_{\mu_x}(r_x)dp(x),\qquad
    D_{\rm real}=\int\operatorname{Ent}_{\nu_x}(f_x)dp(x).
$$
在参考模型中给定观测 $z$ 作后验更新，保持这个后验而改用实际的记录律 $\nu_x^+ W$，所得自旋边缘恰为 $f_x\nu_x$。

**定理。** 固定 $\beta>0$，任意横截面及 $N\ge2$，有
$$
 \boxed{\begin{aligned}
    V_i-b_i\ \le\ D_{\rm real}\ \le\ D_{\rm obs}
                               &\le V_i-b_i+2s_{i+1},\\
   \int \nu_x(|\nabla\sqrt{f_x}|^2)\,dp(x)
                   &\le\tfrac{\beta}{2}(D_{\rm obs}-D_{\rm real})
                    \le\beta s_{i+1}.
 \end{aligned}}                                                      \tag{1}
$$
梯度是 $y$ 所有格点的球面梯度；对 $f_x$ 使用上面的环境欧氏延拓，第二式在用环境梯度时也成立。特别 $D_{\rm real}\ge H_i$。这里控制的是由记录退回实层损失的熵，从 $\nu_x^+$ 走到 $\nu_x^+ W$ 可能先损失很多。

## 二　复制一份后验

先在原路径上取
$$
         H=\sqrt\beta(X+Y)+G,\qquad G\sim\mathcal N(0,I)
$$
其中 $G$ 独立。写 $A(x,h)=c U_{\rm h}(x)\exp(\sqrt\beta x\cdot h-\beta |x|^2/2)$，$U_{\rm h}$ 为水平指数半权，$c>0$ 按首值归一化，使得以标准高斯 $\varphi$ 为参考时 $AA^*=T$。这是[对称分解](alternate.md#四真实球面上的中间转移)。令 $\rho$ 为 $H$ 的边缘，$\kappa_h$ 为给定 $H$ 后 $X$ 的律。给定 $H$ 再独立抽 $X'$ 服从 $\kappa_H$，记
$$
         P=\operatorname{Law}(X,H,X'),\qquad
         \Lambda=\operatorname{Law}(X,X').
$$
两份实层的边缘都是 $p$。置
$$
        Q=p(dx)\nu_x(dy)\,
               \mathcal N\big(\sqrt\beta(x+y),I\big)(dh),
$$
坐标顺序按 $(x,h,y)$。给定 $X=x,H=h$，$Q$ 中的 $y$ 的密度正比于 $A(y,h)d_i(y)$。由于原柱两层的密度为 $d_i(x)T(x,y)a_{i+1}(y)$，这个条件律正好是 $\kappa_h$。给定 $X=x$ 时，$H-\sqrt\beta x$ 在 $Q$ 中服从 $\mu_x$，在 $P$ 中服从 $\nu_x^+ W$。因此
$$
   \frac{dP}{dQ}(x,h,y)=r_x(h-\sqrt\beta x),\qquad
   \Lambda(dx,dy)=p(dx)\nu_x(dy)f_x(y).
$$
从而 $D(P\Vert Q)=D_{\rm obs}$，$D(\Lambda\Vert p\nu)=D_{\rm real}$。

记 $\Gamma_{p,p}$ 为 $T$ 的最优自耦合，再对该自耦合按原高斯核补入 $H$ 得 $Q_*$。用[固定边缘的最小代价](action.md#一配平和单层代价)，
$$
 \begin{aligned}
 D_{\rm real} &= V_i-b_i+D(\Lambda\Vert\Gamma_{p,p}),\\
 D_{\rm obs} &= V_i-b_i+D(P\Vert Q_*).
 \end{aligned}                                                       \tag{2}
$$
事实上若 $\alpha T\alpha=p$，则
$$
        \log\frac{d\Gamma_{p,p}}{d(p\nu)}(x,y)
           =\log\frac{\alpha(x)d_{i+1}(x)}{p(x)}
                        +\log\frac{\alpha(y)}{d_i(y)} .
$$
这是两个单侧项，对任意两边缘同为 $p$ 的耦合取平均均为 $V_i-b_i$。补上共同的高斯记录后仍是同一个公式。

复制的三元组以 $H$ 为中间条件独立点，因此如[真实层复制计算](replica.md#一复制一张外邻)，
$$
 \begin{aligned}
   D(P\Vert Q_*)&=2 C_A(p_i,\rho)-V_i\ge0,\\
   2 C_A(p_i,\rho)-V_i&\le 2s_{i+1}.
 \end{aligned}                                                       \tag{3}
$$
第一式因 $X,H$ 为原半步最优耦合，复制后代价为其两倍，$Q_*$ 以相同实层边缘实现最小代价。第二式用
$C_A(p_i,\rho)+C_A(p_{i+1},\rho)=(V_i+V_{i+1})/2+s_{i+1}$
及 $2C_A(p_{i+1},\rho)\ge V_{i+1}$。由 (2)、(3) 及投影相对熵不增得 (1) 首行。

## 三　条件高斯熵控制梯度

由定义有精确恒等式
$$
      D_{\rm obs}-D_{\rm real}
            =\int p(dx)\int \nu_x(dy)
                        \operatorname{Ent}_{W(y,\cdot)}(r_x).          \tag{4}
$$
对每个 $x,y$，$W(y,\cdot)$ 乘以 $r_x/f_x(y)$ 后为概率。将其相对熵对线性函数作变分，得到
$$
    \left|\int (z-\sqrt\beta y)\,r_x(z)W(y,dz)\right|^2
                     \le 2f_x(y)\operatorname{Ent}_{W(y,\cdot)}(r_x).
$$
左侧是 $|\nabla f_x(y)|^2/\beta$。在固定有限图上 $r_x$ 一致有界，因为 $\nu_x^+$ 相对于 $\nu_x$ 的密度有界，故高斯微分可在积分下作。除以 $4 f_x(y)$ 并用 (4) 就得 (1) 第二行。

这里还能对 $p(dx)\nu_x(dy)$ 换成密度为 $f_x(y)$ 的对称律 $\Lambda$，从而写为
$$
           \mathbb E_\Lambda|\nabla_y\log f_x(y)|^2\le4\beta s_{i+1}.
                                                                    \tag{5}
$$
$\Lambda$ 的每个实层边缘都与原柱完全相同。

## 四　较长自由柱的中心两层

令 $z=Z_{2L+2i+1}/Z_{2L}$。取横截面不变、全长为 $2L+2i+1$ 的真实零场自由柱，中央相邻两层的联合律为
$$
         \pi_*(dx,dy)=z^{-1}d_i(x)T(x,y)d_i(y)d\sigma(x)d\sigma(y).
$$
这两层关于轴向半整数反射对称。写 $\ell=d\Lambda/d\pi_*$，则 $\ell$ 只读两端自旋之和，且
$$
 \boxed{\begin{aligned}
   \operatorname{Ent}_{\pi_*}(\ell)
        &\ge 2iR_i+V_i+\log z\ge(2i+1)H_i,\\
   \pi_*\left(|\nabla_x\sqrt\ell|^2+|\nabla_y\sqrt\ell|^2\right)
        &\le2\beta s_{i+1}.
 \end{aligned}}                                                      \tag{6}
$$
这是对原自由柱的两层参考使用函数不等式的另一入口。

事实上，
$$
  \ell(x,y)=z\,\frac{a_i(x)}{d_{i+1}(x)} f_x(y)
           = z\,\mathbb E_G
                   \frac{(A^*a_{i+1})(\sqrt\beta(x+y)+G)}
                        {(A^*d_i)(\sqrt\beta(x+y)+G)} .
$$
最后一步由 $r_x$ 的密度公式，直接按高斯平移即可核对。故第二个变量的对数梯度就是 (5) 中的梯度，第一个变量用对称性，两者相加并除以四给 (6) 的梯度界。若原模型无外场，这个测试关于共同 $O(N)$ 变换不变。

因 $\Lambda$ 第一边缘恰为 $p_i$，相对熵展开为
$$
  \operatorname{Ent}_{\pi_*}(\ell)
        =D_{\rm real}+p_i\log(a_i/d_{i+1})+\log z
        =2iR_i+V_i+\log z+D(\Lambda\Vert\Gamma_{p,p}).
$$
最后 $z=\langle\psi,T^{2i+1}\psi\rangle$，原始中心 $p_0=\psi^2$ 的一步自耦合重复 $2i+1$ 次，拿这份平稳路径与端权为 $\psi,\psi$ 的真实路径比较，得到 $\log z\ge-(2i+1)V_0$；也可以用[自耦合的实时间延拓](../center-time/concave.md#联合凸性)。结合 $V_i\ge R_i$ 得 (6)。

## 五　两种充分条件

设三维有限整数 $N\ge2$，横截面边长与 $L$ 同阶。考虑普通自由柱的固定中心。以下任一条件都足以沿该列得到中心聚点的轴向平移不变性。条件只需在每个充分大的 $L$ 的一组 $2\le i<L/2$ 上满足，要求该组的 $\sum_i 1/i\ge c\log L$，$c>0$ 固定。取 $0\le\theta<1$。

* 对第一节的真实半柱首层，只须有
  $$
       \int\operatorname{Ent}_{\nu_x}(f_x)dp_i(x)
       \le C\log^\theta(2L)\int \nu_x(|\nabla\sqrt{f_x}|^2)dp_i(x)+C .
  $$
  只需这组 $x$ 相关测试的平均式。比如对所有 $x$ 有同样常数的对数 Sobolev 不等式就足够。
* 对第四节的较长柱，以下式用于上述单个测试即可：
  $$
        \operatorname{Ent}_{\pi_*}(\ell)
              \le C i\log^\theta(2L)\,
                  \pi_*(|\nabla_x\sqrt\ell|^2+|\nabla_y\sqrt\ell|^2)+C i .
  $$

确实若有异常，则[频带截断](band.md#一结论)给 $H_i\ge c'\log i$。在给定指标中可先略去 $i<L^a$，其中 $a>0$ 足够小。再用[相对增量](alternate.md#三一个对所有分解都适用的判据)及 $q_L=O(L\log^2 L)$，对 $\theta<\alpha<1$ 可令
$$
                  s_{i+1}\le\Delta_{i+1}\le H_i\log^{-\alpha}(L)
$$
而删掉的指标权和为 $o(\log L)$。剩余的指标上，上述两条件分别与 (1)、(6) 矛盾。第二项中的因子是 $i$，不是 $L$，两者在所用的一批层距上没有预先给定的固定比例。这里没有证明上述函数不等式。
