# 从完整报告挑出一根可复测的线性方向

在[整盒分离](separation.md)的全部前提下，记
$$
      Y=\sqrt H S+Z,\qquad B=I+H A,\quad
      L(Y)=\sqrt H\, A B^{-1}Y,\qquad
      N(Y)=\mathbb E[S\mid Y]-L(Y).
$$
$S$ 是原始实自旋表除以 $\sqrt{X_R}$。有可仅由 $Y$ 选出的单位向量 $e=e(Y)$，使在真实联合律下
$$
      \boxed{\qquad
       e^\top N(Y)\ge H^{1/2-o(1)},\qquad
       e^\top(S-L(Y))=(1+o_{\mathbb P}(1))e^\top N(Y)
        \qquad}                                                     \tag{1}
$$
第一项以趋一概率成立。方向可按[局部旋转场](separation.md#投掉最大的协方差方向)的确定公式选择，不必计算整盒后验均值。与[典型得分的范数下界](score.md)相比，第二项还要求所选方向在真实信号本身得到确认。

## 一根方向

按[整盒分离 (8)](separation.md)取 $F=B_0 V$，并令
$$
       Z_0(Y)=F^\top B^{-1}Y-\operatorname{tr}D F .
$$
该文的结果给 $Z_0\ge c m$ 的概率趋一，以及
$$
       \sup_y(\|F\|^2+\|D F\|_{\rm HS}^2)
                         \le C T^2 m/n ,
        \qquad m=H^{2-o(1)},\quad T=H^{o(1)},\quad n=T^{2/3+o(1)}.
$$
因为 $\sqrt H (S-L(Y))=B^{-1}Y-Z$，有逐样本等式
$$
       \sqrt H F^\top(S-L(Y))
                       =Z_0(Y)-(F^\top Z-\operatorname{tr}D F).
$$
给定 $S$，对标准独立噪声 $Z$ 做两次高斯分部积分，得到
$$
   \mathbb E(F^\top Z-\operatorname{tr}D F)^2
      =\mathbb E\left[\|F\|^2+\operatorname{tr}((D F)^2)\right]
      \le C T^2 m/n=o(m^2).
$$
所以等号左边为 $Z_0+o_{\mathbb P}(m)$。给定 $Y$ 再作条件 Jensen，换成 $\sqrt H F^\top N$ 后仍有相同结论。取 $e=F/\|F\|$，零向量处任取固定方向，由上述确定上界即得 (1)。

## 只增加一个很弱的读数

取任意固定 $0<\delta<1$，在第一份报告以后，再给
$$
                  B' = H^{(-1+\delta)/2} e(Y)^\top S+Z',
$$
$Z'$ 是新的一维独立标准实高斯。则
$$
                   B'-H^{(-1+\delta)/2} e(Y)^\top L(Y)
                                  \ge H^{\delta/2-o(1)}
$$
的真实概率趋一。若把 $S$ 换成同协方差高斯，保留完全相同的取向和复测规则，给定第一份报告后左端为中心高斯，方差至多
$1+H^{-2+\delta}$，因为此时条件协方差 $A B^{-1}\preceq I/H$。所以匹配试验中的概率至多 $\exp(-H^{\delta-o(1)})$。追加的精度算子范数是 $H^{-1+\delta}\to0$。把它换成 $H$ 时也有相同的判别，此时真实阈值为 $H^{1-o(1)}$，高斯条件概率至多 $\exp(-H^{2-o(1)})$。

这里使用的方向依赖第一次高精度报告。若方向事前固定，原始协方差算子有界，便不可能有 (1) 中这样的增益。

## 给定报告后的两份剩余量

对每个 $s\in[H/2,H]$ 用强度 $s$ 定义 $Y_s,L_s,N_s,C_s$，其中 $C_s$ 为真实条件协方差。给定 $Y_s$，取两份条件独立信号 $S^{(1)},S^{(2)}$，则对除去相对长度 $o(1)$ 的一组确定时刻以外，
$$
 \boxed{\quad
       \langle S^{(1)}-L_s,S^{(2)}-L_s\rangle
                   =(1+o_{\mathbb P}(1))\|N_s\|^2,\qquad
         \Pr\{\|N_s\|^2\ge H^{1-o(1)}\}\to1 .
          \quad}                                                    \tag{2}
$$
第二式直接由[典型得分下界](score.md)在任意 $s\asymp H$ 使用，故小量可在该区间统一。第一式的左端给定报告后均值为 $\|N_s\|^2$，方差为
$$
                     \operatorname{tr} C_s^2+2N_s^\top C_s N_s.
$$
由[纯噪声熵](renyi.md)及其导数比较，
$\int_0^H\mathbb E\operatorname{tr} C_s^2ds\lesssim H^{3/2}+H\log R$。当 $2H\le cR$ 时用该文的界，其余 $H$ 与 $R$ 可比时直接用 $\mathbb E\|S\|^2\lesssim R^{3/2}$。所以在去掉相对长度 $o(1)$ 的时刻后有 $\mathbb E\operatorname{tr} C_s^2\le H^{1/2+o(1)}$。由 Markov 和条件 Chebyshev 即得 (2)。若以匹配高斯为先验，左侧条件均值为零，条件方差至多 $\operatorname{tr}A^2\lesssim\log R=H^{o(1)}$。
