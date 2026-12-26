# 原格白报告的噪声余项和中心格差得分

**原格定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta_\chi$ 假设 W。记 $G(z)=E[s_0\cdot s_z]$，$a_R^2=G(Re_1)/2$，$q=2\Delta$。取整数 $R\ge1$，在格点上用测度 $dm(i)=R^{-3}$，实双色空间记为 $\mathcal H=\ell^2(dm;\mathbb R^2)$。所有算子只用有限组位置，允许取其公共有限包络。置
$$
          X_i=s_i/a_R,\qquad
          C_R(z)=G(z)/(2a_R^2),\qquad
                C f(i)=\sum_j C_R(i-j) f(j)\,dm(j).
$$
因此 $C$ 在有限位置上的限制为 $X$ 的协方差算子。标准高斯取 Hilbert 空间的标准，特别在 $\mathcal H$ 自身的格点值方差为 $R^3$。给定有限秩实算子 $B$，读
$$
                    Y=B X+W,\qquad \|B\|_{\rm op}\le U,
$$
$W$ 为独立标准高斯。$U\ge2$，报告读取的格点和所有待测点的总直径至多 $UR$。下文 $U$ 的多项式均与格距、秩无关，不要求柱曲率或单盒恢复。

## 结论

记 $m_i=E[X_i\mid Y]$，$n=E[W\mid Y]$，置
$$
                      r_i=m_i-(C B^* n)_i.
$$
$\nabla_R$ 表各轴的中心格差乘 $R$，即 $\nabla_{R,a} f(i)=R(f(i+e_a)-f(i-e_a))/2$。对每个固定 $p\ge2$ 和 $0<\eta<D_2-q$，有
$$
  \boxed{\quad
     \|r_i\|_p+\|\nabla_R r_i\|_p\le C_p U^b,\qquad
     \|\nabla_R r_i-\nabla_R r_j\|_p
              \le C_p U^b(|i-j|/R)^{1/2+\eta}.
      \quad}                                                         \tag{1}
$$
同样可取前差或后差。$D_2$ 是真二荷维数，$q<D_2<3/2$。

在实际白报告上把磁信号改为 $B(X+t\mathcal D X)$，其中
$$
                (\mathcal D X)_i=v_i\cdot\nabla_R X_i+c_i X_i .
$$
速度和权自定，不随数据变。$S_{\mathcal D}$ 是这一报告族在 $t=0$ 的真实得分。令 $D$ 含 $B$ 所读的全部位置，$\mathcal D C$ 在 $D\times D$ 上取核时先在完整格上对第一位置作差分。则
$$
 \boxed{\quad
     \|S_{\mathcal D}\|_p
      \le C_p U^b \left(\|v\|_{\ell^2(D,dm)}+
              \|c\|_{\ell^2(D,dm)}
             +\left\|\tfrac12(\mathcal D C+(\mathcal D C)^*)\right\|_
                                              {{\rm HS}(D)}\right).
      \quad}                                                         \tag{2}
$$
特别对 $q<q'<3/2$，右端括号至多为
$$
      C U^b\left(\|v\|_2+\|c\|_2+
        \left[\sum_{i,j\in D}
         \frac{|v_i-v_j|^2\,dm(i)dm(j)}
               {((1+|i-j|)/R)^{2+2q'}}\right]^{1/2}\right).
$$
这是因为中心格差保留裸二点的反对称导数。因而每个固定光滑速度的完整白表得分已有原格的统一多项式界。这里 $R$ 的一次系数留在格差以内。

## 原格消矩层

先证 (1)。只须考虑在所读每点作任意强度至多 $U$ 的独立逐点报告，即 $B$ 是逐点乘子。在一般情形，取一张更强的完整表 $Z=2U X+N$，以
$$
        Y=B Z/(2U)+Q^{1/2}\xi,\qquad Q=I-BB^*/(4U^2)
$$
给出原表，$\xi$ 是新独立标准高斯。由 $X\to Z\to Y$ 的 Markov 性，$E[E[X\mid Z]\mid Y]=m$。又 $E[N\mid X,Y]=B^*(Y-BX)/(2U)$，故 $E[E[N\mid Z]\mid Y]=B^*n/(2U)$。从而强表余项的条件平均恰为弱表余项。此处强表可在任意需要的有限扩大域上取。

以下在逐点表证明。因 $\chi_R\asymp R^3 a_R^2$，可用[任意强度的原格预测](../entropy/long.md)。取
$$
      0<\eta<\eta_0<D_2-q<\alpha<3/2-q'<3/2-q ,
$$
$q'$ 在此选得足够接近 $q$。记 $M'$ 为任意一张这样的子表上的条件平均，允许各点强度下降。由所引文 (1)、(2) 及正规变化，$1\le l\le R$、$|i-j|\le Cl$ 时有
$$
 \begin{aligned}
     \|M' X_i\|_p&\le C_p U^b,\qquad
     \|M'(X_i-X_j)\|_p\le C_p U^b(l/R)^\alpha,\\
     \|M'(X_i X_j^{\mathsf T})-C_R(i-j)I_2\|_p
               &\le C_p U^b(l/R)^{\eta_0}.
 \end{aligned}                                                       \tag{3}
$$
同点包含在第二行。其归一因子正是 $(b_R/G(Re_1))/(b_h/G(he_1))$ 的常数倍，$h=1\vee |i-j|$，$b_h$ 为真二荷二点平方根。

用[同轴格差分解](../entropy/batch.md#每个目标的一组尺度)。对 $l=1,2,4,\ldots$，取格点概率卷积核 $\psi_l$，由固定光滑窗缩放，$\psi_1=\delta_0$。卷积核在此用通常的格点和。置
$$
       P_l=1-(1-\psi_l)^{*m_*},\qquad L_l=P_l-P_{2l},
$$
$1$ 为卷积单位，$m_*=3K+1$ 充分大。对 $L_l$ 还允许先取任意不超过两次的单位格差，再乘相应次数的 $l$。这只需将格差全放到首个 $\psi_l-\psi_{2l}$，其余 $3K$ 个卷积差保留。每份所得核 $\lambda_l$ 有界总变差、系数至多 $C l^{-3}$、总和零，支于半径 $C_K l$ 内。记 $H=(\lambda_l*X)_i$，$G_H(z)=E[H^1 X_z^1]$。

取 $h=l/R$，$d=h^{1-\sigma}$，$\sigma>0$ 小到
$$
            (1-\sigma)(3/2+\eta_0)>3/2+\eta .
$$
只看 $h$ 充分小的层。先读 $B_{dR}(i)$ 外的报告，记相应条件平均为 $M_0$。由[任意强度留白 (1)](../entropy/growth.md#结论)，$K$ 足够大时
$$
                    \|M_0 H\|_p\le C_p U^b h^3 .                   \tag{4}
$$
确实首窗先改用自身 $a_l$ 的单位满足[留白窗条件 (1)](../entropy/void.md#结论)，此时系数绝对和至多 $C/a_l\le C/a_R$，绝对二点矩有界。余下每个差分按实际位移作三轴望远镜，取其中同一轴上的 $K$ 次差，前后所有根仍与报告有 $dR$ 的固定比例间隔。$a_l/a_R\lesssim h^{-q'/2}$，所引估计中可取 $(h/d)^J$ 的任意固定 $J$，足以支付此损失和对数。若引用处含真过去，先将真面放在目标后方 $R$ 的固定倍，最后投回所读报告。

## 在小盒内恢复报告

用精度时间 $0\le t\le1$ 把球内原报告补齐，令 $M_t$ 表当前预测，$I_t$ 为内区的高斯创新，$B_0$ 为 $B$ 在球内的限制。终值 $M_1$ 即原表预测。由 (3)，在球内有
$$
     \|\operatorname{Cov}_t(H,X_z)-G_H(z)I_2\|_p
                   \le C_p U^b(d^{\eta_0}+h^\alpha)
                   \le C'_p U^b d^{\eta_0}.
$$
第一项用 (3) 第二行对每枚卷积位置，乘积均值项因 $\lambda_l$ 消常数用第一行。以球内 $\mathcal H$ 范数求和再取 $p$ 阶矩，多出 $C d^{3/2}$。按[同一创新的消去](noise.md#创新中消去共同核)，
$$
 \begin{aligned}
   M_1 H-M_0 H&=\int_0^1\operatorname{Cov}_t(H,X) B_0^*dI_t,\\
   n_{\rm 内}&=I_1+B_0\Big(\int_0^1 M_t X\,dt-M_1 X\Big).
 \end{aligned}
$$
第一式中的协方差核按 $dm$ 作用。两式相减扣去 $G_H B_0^* n_{\rm 内}$ 时，鞅部分按平方函数界付 $C U^b d^{3/2+\eta_0}$，余项用 (3) 及
$$
      \sum_{z\in B_{dR}(i)} |G_H(z)|\,dm(z)\le C d^{3-q'} .
$$
这是由 $|C_R(z)|\le C((1+|z|)/R)^{-q'}$ 于单位范围及卷积总变差得到。

球外的核满足
$$
     \left(\sum_{|i-z|\ge dR}|G_H(z)|^2dm(z)\right)^{1/2}
                           \le C_K U^b (h/d)^K d^{3/2-q'} .
$$
此处求和只到报告点。确实[分离格差](../../ward/flux/chart.md#结论)给 $k$ 次单位格差
$|\delta^k G(x)|\le C_k G((1\vee\lfloor c|x|\rfloor)e_1)(1+|x|)^{-k}$。在 $|x|\ge dR/2$ 取 $K$ 枚小位移差，各付 $C l/(1+|x|)$。按位置二进求和即得，超出 $R$ 的范围只付 $U$ 的固定幂。与 $n$ 的配对按白噪声条件收缩即可。由 (4) 和 $3-q'>3/2+\eta_0$，取足够大的 $K$，有某个 $s>3/2+\eta$ 使
$$
                   \|(\lambda_l*r)_i\|_p\le C_p U^b h^s .          \tag{5}
$$

最后一层取 $l\asymp R$ 的 $P_l$，相应估计直接由 (3)、二点局部平方可积和白噪声投影成立。每层的一次物理格差付 $h^{-1}$，二次付 $h^{-2}$。求相隔 $u$ 格步的一阶格差之差时，逐层再取 $\min(1,|u|/l)$。二进求和即得 (1)。

## 同一强报告上的得分

用本页首节的 $Z,Y,\xi$ 共同实现，强表位置集 $D'$ 包含 $D$ 和它的所有近邻。记 $r^Z,n^Z$ 为相应的余项及噪声预测。令 $J=(\mathcal D C+(\mathcal D C)^*)/2$ 在 $D$ 上作用。则有原格恒等式
$$
       S_{\mathcal D}(Y)
           = E\left[
            \left\langle\xi,\ Q^{-1/2}B
                       (\mathcal D r^Z+2U J n^Z)\right\rangle
                                 \,\middle|\,Y\right].               \tag{6}
$$
确实，逐点高斯平移给光滑有界表函数 $F$ 的真实导数
$$
       E[F S_{\mathcal D}]=
         E\langle DF,B\mathcal D X\rangle
             =E\langle DF,B\mathcal D(r^Z+2U C n^Z)\rangle.
$$
第二步在 $Z,\xi$ 上给定，$r^Z+2U C n^Z$ 是强表的条件预测。对 $n^Z$ 先还原成强表噪声 $N$，再作高斯分部积分，$D$ 外的噪声方向没有贡献。剩余位置导数只与实对称的 $B^*D^2 F B$ 配对，恰可对称化为 $J$。再对独立 $\xi$ 分部积分即得 (6)，这和[连续公式](motion.md#一份共同的强报告)使用相同的真实报告律。

按 Jensen、(1) 和白噪声的条件收缩即得 (2)。最后，以标量核表示 $2J$ 恰为
$$
     (v_i-v_j)\cdot\nabla_R C_R(i-j)+(c_i+c_j)C_R(i-j).
$$
上述格差界给出所列显式上盖。对 $v$ 为常向量、$c=0$ 有 $J=0$，但这条格上恒等式本身还未给出得分为零。
