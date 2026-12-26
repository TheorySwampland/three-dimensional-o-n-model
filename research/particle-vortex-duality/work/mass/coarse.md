# 末层实标签的两块精确协方差

**研究推导，待复核。** 取 GG 深窗末层实 Hessian $H$。采用[线性化式 (2)](../gauge/hessian.md#线性化)，$d>0$ 固定充分小，$L=5^N,\ N\ge1$，$\epsilon=d/L$，$K_N=L\,\mathrm{pin}(N)/2$。实站标签记 $r$，实键标签记 $l$。记 $\mathcal P$ 为细站到粗站的块平均、$\mathcal B$ 为细键到粗键的线平均，$\nabla_f,\nabla$ 为两种站点梯度，$D_f,D$ 为两种键到面外差分。均不除格距，$\Delta_f=\nabla_f^*\nabla_f$ 取正。先在周期格，核坐标为标签所属站。

## 协方差与衰减率

设 $C=H^{-1}$。两块 $C_{rl}=0$，且
$$
 \boxed{\begin{aligned}
      C_{rr}&=L\mathcal P(\Delta_f+8\kappa\epsilon^2)^{-1}
                      \mathcal P^*+\frac{I}{\mathrm{pin}(N)},\\
      C_{ll}&=L\mathcal B(D_f^*D_f+\epsilon^2)^{-1}
                          \mathcal B^*
                  +\frac{\nabla\nabla^*}{d^2\,\mathrm{pin}(N)}.
 \end{aligned}}                                                     \tag{1}
$$
确实，真空线性化中的虚部为 $v$，细键为 $a$。以 $a'=a+\epsilon^{-1}\nabla_f v$ 代换。由逐步线段相消，
$\mathcal B\nabla_f=L^{-1}\nabla\mathcal P$，故
$$
        \eta_b l=\mathcal B a'-d^{-1}\nabla\mathcal P v .
$$
此时细键的二次型即 $D_f^*D_f+\epsilon^2$，$\mathcal P v$ 是独立的自由实向量，代价 $2K_N\|\mathcal P v\|^2$。实站标签对应均值 $\mathcal P u$ 加同样代价的独立误差。对任意线性测试用[平方配对取上确界](../gauge/hessian.md#只对曲率作对偶)，利用 $e_f^2/\eta_b^2=L$ 得 (1)。这里 $\mathrm{pin}(N)=2(1-1/25)/(1-25^{-N})$，见[原定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L84)。

记 $m_-=1$ 对应键、$m_+=\sqrt{8\kappa}$ 对应站，符号按电荷共轭奇偶。置
$$
              a_\pm=2L\,\operatorname{arsinh}
                              (m_\pm d/(2L)).
$$
对任一 $\sigma>0$，有与层数及体积无关的界
$$
             |(C_{\pm})_{ij}|
                  \le C_{\kappa,d,\sigma}
                    e^{-(1-\sigma)a_\pm\,\operatorname{dist}(i,j)} .
                                                                    \tag{2}
$$
这里和下文用周期最大范数。对所有充分大有限环面，两块 $C$ 也有共同严格正的上下谱界，由[已有的 Hessian 界](../gauge/coarse.md#末层的输入)。

为证 (2)，细键逆为
$(I+\epsilon^{-2}\nabla_f\nabla_f^*)(\Delta_f+\epsilon^2)^{-1}$
逐分量作用。对正质量 $m\epsilon$ 的无限细格标量逆，取 $r$ 为位移的最大坐标绝对值，沿该轴先 Fourier 反变换得到横向 $p$ 积分，振幅为
$$
        \frac{e^{-\omega(p)r}}{2\sinh\omega(p)},\qquad
     \omega(p)=2\operatorname{arsinh}
             \big(\sqrt{m^2\epsilon^2+\widehat p^2}/2\big),
          \qquad \widehat p^2=4\sum_{i=1}^2\sin^2(p_i/2) .
$$
至多两次差分各只付 $C\omega(p)$，$r\ge3$。保留 $(1-\sigma)\omega(0)$ 的指数率后，余下积分为 $O_\sigma(r^{-1-j})$，$j$ 为差分阶数，用 $\omega\asymp m\epsilon+|p|$ 即得。两个平均每行非负且和一，支撑在 $O(L)$ 内。相距充分多个粗格步时 $r\ge L(\operatorname{dist}-C)$。乘回 $L$ 及可能的 $\epsilon^{-2}$ 得 (2)，周期格直接周期求和。近处用已有的共同谱界。以下记键块的逆为 $H_-=C_{ll}^{-1}$。

## 键块的逆在更宽带中解析

此处用实轴站坐标 Fourier 符号，不将每种键移到中点。记 $D(q)_i=e^{iq_i}-1$，本节单独用 $D(q)$ 表**站点梯度符号**。星号在复动量处均按从实轴解析延拓理解。以 $\theta$ 为粗格动量，$q=(\theta+2\pi k)/L$，每轴取 $L$ 个代表，$|k_i|\le(L-1)/2$。令
$$
  b_j(q)=L^{-1}\sum_{h=0}^{L-1}e^{i h q_j},
       \qquad b(q)=\prod_j b_j(q),\qquad
      P(q)=d^2+L^2 D(q)^*D(q).
$$
由 $\mathcal B$ 在方向 $j$ 上的平均符号 $b b_j$ 以及梯度换元，(1) 给
$$
 \begin{split}
    C_{ll}(\theta)&=F(\theta)
             +d^{-2} n(\theta) D(\theta)D(\theta)^*,\\
     F_{jj}&=\sum_q\frac{|b b_j|^2}{P(q)},\qquad F_{ij}=0\quad(i\ne j),\\
     n&=\mathrm{pin}(N)^{-1}+\sum_q\frac{|b|^2}{P(q)} .
 \end{split}                                                       \tag{3}
$$
这些是在各层的连续动量符号，有限环面取样。对足够小的 $d$，存在与 $L,d$ 无关的 $c>0$，$H_-(\theta)$ 延拓到 $|\operatorname{Im}\theta|_\infty<c$ 并有统一上界。各层的极限形式也一样，在略小带内 $L\to\infty$ 一致收敛。特别其卷积核满足
$$
                          |(H_-)_{ij}|
                       \le C e^{-c'\operatorname{dist}(i,j)}.        \tag{4}
$$

先取实部在 $[-\pi,\pi]^3$，虚部充分小。对 $k\ne0$ 有 $\operatorname{Re}P(q)\ge c |k|^2$，$|b_j|+|b_j^*|\le C/(1+|k_j|)$。故所有非主项都在固定带上一致解析有界，并有一致极限。主项用 $q_0=\theta/L$。在离原点固定距离的实区，各 $F_{jj}$ 都有统一正下界，因为主项 $|b_j|\ge2/\pi$，$n$ 也有正下界。由
$$
 H_-= F^{-1}-
     \frac{n F^{-1}D(\theta)D(\theta)^*F^{-1}}
                      {d^2+n D(\theta)^* F^{-1}D(\theta)}
$$
得这一部分的统一解析带，分母在实区有共同正下界。

在原点附近，令 $P_0=P(q_0)$，$U=P_0 F,\ v=P_0 n$。它们及 $U^{-1}$ 在固定小球有统一界。把 $U,v$ 写成各自的主项加 $P_0$ 乘有界解析函数。利用 $D_j(\theta)=L b_j(q_0) D_j(q_0)$ 得
$$
    d^2+v D(\theta)^*U^{-1}D(\theta)
       =d^2+L^2D(q_0)^*D(q_0)+P_0 O(|\theta|^2)
       =P_0(1+O(|\theta|^2)).
$$
右端余项在除以 $P_0$ 后仍解析。代回逆式，第一项 $P_0 U^{-1}$，第二项约去 $P_0$ 后亦有统一解析界。选定球的半径后再选小 $d$ 即可。这也给极限的断言和 (4)。

## 零横动量附近

沿 $\theta=(0,0,t)$，$H_-$ 为对角阵。各横向元为 $P_0/U_{jj}$，时间元为 $d^2(1+O(t^2))/U_{22}$ 的解析非零函数，由上式即可。故在这条轴的 $|\operatorname{Im}t|\le 4d$、$|\operatorname{Re}t|\le\pi$ 内，行列式只有
$$
                        t=\pm i a_-
$$
两个零点，各为二重。轴上 $P_0=d^2+4L^2\sin^2(t/(2L))$，零点单重，给相同位置的两个横向模。带外侧远离原点的部分用 (3) 的一致解析有界性和实轴可逆性，可在减小 $d$ 后统一处理。在 $L\to\infty$ 的极限为 $\pm i d$。这里说的是裸 Gaussian 矩阵逆的零点。对真实模型尚须控制自能项。
