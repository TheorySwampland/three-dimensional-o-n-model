# Mehler 算子容许在一处相差一个角指标

**研究推导，待复核。** [极坐标割](polar.md)的同边估计还可在任意两处读数之间使用。常数不依赖两处的距离。下面把变指标的算子估计与选边的应用分开。

## 变指标的单侧平方

沿用所引稿 $v,r,k,d\lambda_0,Q_t,\psi_l$。对每份整数表 $\ell$ 用 $Q_t^\ell$ 表 Mehler 算子在该角 Fourier 空间的正核，$0\le t\le1$。固定总荷零的表 $q$，取任意一条割边 $j$，令 $k=q+\delta_j$ 或 $k=q-\delta_j$。在 $j$ 处写 $y_j=(r\cos\phi,r\sin\phi,v)$，$n=|q_j|$。对任意平方可积函数 $F$ 有
$$
 \boxed{\quad
   \int \frac{\psi_{b,q}}{\psi_{a,q}}\,
           |Q_t^k F|^2\, (1+|y_j|^2)^p\,d\lambda_0
      \le C_p\int |F|^2(1+|y_j|^2+n)^p\,d\lambda_0,
          \qquad p=0,1 .
       \quad}                                                       \tag{1}
$$
系数 $a=e^{-t}c,b=e^t c$ 如前，常数只依赖割边强度的上界。特别在 $p=0$ 时没有次数或半径的费用。$\psi$ 为无插入的半图系数，$F$ 可以取来自其它位置的有号首段读数。

### 半径零点

$t=0$ 直接成立。记 $\rho=e^{-t},\ \tau=1-\rho^2$，$r,u$ 分别为算子核在 $j$ 处的输出、输入半径。对所有正核以 $d\lambda_0$ 作底，记 $K^\ell$ 为 $Q_t^\ell$ 的核。两核之比为
$$
       R(r,u)=\frac{K^k}{K^q}
               =\frac{I_{|k_j|}(\rho r u/\tau)}{I_n(\rho r u/\tau)} .
$$
若 $|k_j|=n+1$ 则 $R\le1$。若 $|k_j|=n-1$，用 $I_{n-1}(x)=I_{n+1}(x)+(2n/x) I_n(x)$ 得
$$
                R\le1+\frac{2n\tau}{\rho r u} .
$$
后一情形在 $u=0$ 的损失须在作 Cauchy 时同时处理。置
$$
               D(u)=1+n\tau/u^2 .
$$

回顾用 $Q_t^q$ 积分 $\psi_{l,q}$ 的正核，$l=c$ 或 $b$。给定实际可见坐标后，归一化的 $j$ 处输入半径 $u$ 有[两份 Bessel 因子的密度](polar.md#极坐标权在-mehler-算子下的变化)。因此
$$
     \mathbb E[u^2\mid r]\le C(1+r^2+n),\qquad
     \mathbb E[u^{-2}\mid r]\le (2\tau n)^{-1}\quad(n\ge1).
                                                                    \tag{2}
$$
第二式只需将两个 Bessel 系数同时展开。$u^2/(2\tau)$ 是形状参数至少 $n+1$、率一的 Gamma 律的正混合。可见坐标的条件二次矩也至多为 $C(1+|v|^2)$，且在给定实际可见坐标后与半径独立。各个界一致，积分回去仍成立。特别
$$
                Q_t^q(D\psi_{c,q})\le\tfrac32\psi_{a,q}.
$$

按 $K^q$ 作 Cauchy，得到
$$
       |Q_t^k F|^2
       \le Q_t^q(D\psi_{c,q})\,
                  \int K^q\,\frac{R(r,u)^2 |F|^2}{D(u)\psi_{c,q}}
                                                         \,d\lambda_0 .
$$
将其代入 (1) 左边，再用 $K^q$ 的对称性。现在在输入半径 $u$ 给定下，按 $K^q\psi_{b,q}$ 对输出位置积分，归一因子为 $\psi_{c,q}$。对 $n\ge1$，反向使用 (2) 有
$$
       \mathbb E\!\left[
         \left.\frac{R(r,u)^2}{D(u)}\right| u\right]
       \le C\,\frac{1+n^2\tau^2 u^{-2}(2\tau n)^{-1}}
                         {1+n\tau/u^2}\le C .
$$
再乘 $r^2$ 后，上界变为
$$
           C\,\frac{1+u^2+n+n^2\tau^2/u^2}{1+n\tau/u^2}
                         \le C'(1+u^2+n).
$$
实分量的二次矩按条件独立性处理，$n=0$ 时只用 $R\le1$ 即可。这就证明 (1)。

## 首穿位置与普通导数位置

在[高斯割的旋转 (3)](polar.md#旋转与标记)上，$Y_{a,e;k}^\chi$ 是左侧先在割边 $e$ 穿出的产生向量的第 $k$ 个角系数。右侧 $m_{b,q}$ 是 $X_g$ 的可见预测。取同文三维格点、窗和极限的全部假设，写
$$
      h_j(q)= r_j|\partial_{x_j}m_{b,q}|+
                                      |x_j|\,|\partial_{r_j}m_{b,q}|.
$$
对任意非负的预定边表 $D=(D_{ej})$，在各项内 $q=k-\delta_j$，有
$$
 \boxed{\quad
   \int_0^1\sum_{e,j}D_{ej}\int\sum_{\sum k=1}
       |Y_{a,e;k}^\chi|\,\psi_{b,q}\,h_j(q)\,d\lambda_0\,dt
                 \le C \|D\|_{\rm op}\sqrt{S(f)/R} .
         \quad}                                                     \tag{3}
$$
算子范数取两份边计数空间之间的二次范数。$S(f)$ 是原图只穿一次的质量。比如指示表每行至多 $l$ 枚、每列至多 $m$ 枚，右边至多 $C\sqrt{lm\,S(f)/R}$。两位置之间可相距任意远。若限制到每条首穿边周围半径 $d$ 内取普通导数，可用 $l,m\le C(1+d)^2$。

证明时，令 $\mathcal F_e^\chi=\Psi_c L_c^\chi(f,i(e))$，$\mathcal F_e=\mathcal F_e^1$，并置
$$
               s_e=J_e\int\mathcal F_e^2\,d\gamma,\qquad
                         \sum_e s_e=2 S(f).
$$
这里 $\gamma$ 为原全色高斯，未展开角。由[产生算子与 Mehler 的交换](../onset/create.md#同一组-mehler-演化)，$Y_{a,e;k}^\chi=Q_t^k Y_{c,e;k}^\chi$。在 (1) 用 $p=1$，需要
$$
       \int\sum_{\sum k=1} (1+|y_j|^2+|k_j|)
                        |Y_{c,e;k}^\chi|^2 d\lambda_0\le C s_e .
                                                                    \tag{4}
$$
在原高斯坐标上，$Y_{c,e}^\chi$ 是
$$
         \tfrac12 c_e(y_e^1+\mathrm i y_e^2-
                             \partial_{y_e^1}-\mathrm i\partial_{y_e^2})
                                                   \mathcal F_e^\chi .
$$
$\mathcal F_e^\chi$ 的任何固定次数实坐标导数的模，都由常数倍的 $\mathcal F_e$ 控制，因为每个线性指数系数有界。故 $|Y_{c,e}^\chi|+|\partial_{\phi_j}Y_{c,e}^\chi|$ 至多
$C c_e (1+|y_e|)(1+|y_j|)\mathcal F_e$。平方后乘固定次局部多项式仍可按 $s_e$ 支付，见[中心割的高斯混合](polar.md#回到中心割)。对角导数作 Parseval 得 (4)。

于是对每对 $e,j$ 先用 (1) 及 Cauchy，(3) 中该项至多为 $C\sqrt{s_e d_j}$，其中
$$
        d_j=\int_0^1\mathbb E_t\left[
                 |\partial_{x_j}m_b|^2+|\partial_{r_j}m_b|^2\right]dt .
$$
由[预测增量 (2)](polar.md#极坐标的正转移)有 $\sum d_j\le C/R$，按算子范数合计得到 (3)。

### 先合并起侧的全部首穿边

改取 $Y_{a;k}^\chi=\sum_e Y_{a,e;k}^\chi$。对任意预定非负列 $D_j$，
$$
 \boxed{\qquad
    \int_0^1\sum_jD_j\int\sum_{\sum k=1}
          |Y_{a;k}^\chi|\,\psi_{b,k-\delta_j}\,h_j(k-\delta_j)
                                      \,d\lambda_0\,dt
            \le C \|D\|_2/\sqrt R .
          \qquad}                                                  \tag{5}
$$
因而任何预定的 $o(R)$ 条割边上的普通导数合计不产生极限贡献。这里保留每个 $k$ 上的绝对值，先按首穿位置求和。

只须将 (4) 左边换用 $Y_{c;k}^\chi$ 并证一致有界。按[首段的 Hermite 展开](../onset/create.md#产生一根割边腿)，在全实坐标的正交归一 Hermite 基中，每个实输出的产生向量在加入 $|\chi|\le1$ 后，逐项系数的模都至多是未筛选时的非负系数。确实每个系数保留内部实色的正配对，每枚首段测试只乘一次。实坐标的乘法与普通导数在这组基中的系数均非负。故控制复输出时可把它拆成两个实输出，角微分也可拆成两项 $y_j^1\partial_{y_j^2}$ 和 $y_j^2\partial_{y_j^1}$。逐项以未筛选的 $Y_c^1$ 计算二次均值即可。

对未筛选的每个实色，向量是给半图插入相应 $s_f^a$ 所得的原系数函数。对 $y_j$ 一次普通导数只额外乘一枚有界的实际自旋。乘 $y_j$ 后取平方，先对记录积分即得格边高斯的二次矩，多出的因子仍一致有界。对剩余的两份磁窗用普通二次矩的 Cauchy。由此对 $Y_c^\chi$ 的角导数及乘一次 $y_j$ 后的范数都得到统一上界。对筛选函数的这些微分估计可先作有限 Hermite 投影，再用逐项支配传到二次均值极限。于是由 (1) 和 $\sum d_j\le C/R$ 得 (5)。

两式只控制旋转恒等式的普通导数。对于逐位置稠密且两端同时读到的表，或整数荷的移位差，这些估计还不够。
