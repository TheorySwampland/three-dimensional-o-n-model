# 任意弱外端进入完整内盒后的时间必可见

**研究推导，待复核。** 三维最近邻临界自由 XY，磁高斯反设 W，没有纯接触协方差子列。取[普通上纪录](../clock/volume.md#结论)及[磁链](../branch/identity.md)的共同极限，$G,K$ 为一荷、二荷核，$\alpha>0$ 为链系数。任意有限图 $0\le J\le\beta_\chi$，$Q_{L_R R}$ 内的全部边为原临界值，$L_R\to\infty$。外端 $w$ 在该盒之外。沿用[内区一访](response.md)的实际终点权
$$
      h_R(b)=G^J_{wb}/\bar h,\qquad
      \bar h=|Q_R|^{-1}\sum_{b\in Q_R}G^J_{wb}>0,
              \qquad N=R^3,\quad m_R=N b_R .
$$
不需要 $\bar h$ 的量级信息。按格胞取 $h_R$ 的一个局部弱聚点 $h$。

则[一访密度](response.md)的上端必取等，即
$$
   \boxed{\begin{aligned}
            \lambda(x)&=\alpha h(x)\qquad\text{几乎处处},\\
     \frac1{N\bar h}\sum_b\int\sum_x
          \frac{T_x}{m_R}\delta_{(x/R,b/R)}\,d\mu^J_{wb}
                 &\longrightarrow \alpha h(x)G(x-b)\,dx\,db .
   \end{aligned}}                                                   \tag{1}
$$
取非负非零光滑紧支终点窗 $f$，按 $f(b/R)$ 对桥求和归一化。以 $B$ 记真实终点定标位置，$\mathcal T$ 为全程实际时间除以 $m_R$ 后的空间测度。则在每个共同聚点，
$$
           \Pr\{\mathcal T(B_r(B))>0\text{ 对全部 }r>0\}=1 .
                                                                    \tag{2}
$$
这里的时间可以发生在首次到达任意给定终点小胞以后。尚未限制到一段原始步列不离盒的历史。

## 给整条路径乘一个时间衰减

以
$$
       d\nu_R=\frac1{N\bar h}\sum_b d\mu^J_{wb},\qquad
       \mathcal T_R=\frac1{m_R}\sum_x T_x\delta_{x/R}
$$
表示未归一化的测度和格点时钟。可先共同保留终点和任意紧区的时间测度，终点限在固定紧集时有全部固定阶的统一时间矩，由[相对高矩 (2)](../interiorbox/power.md)得到。记 $\nu$ 为共同聚点。

取非负连续紧支的 $v$，$E_v=\exp[-\mathcal T_R(v)]$。在[随机根闭迹削弱 (3)](damping.md#二点和一访)中用速率 $v(x/R)/m_R$，读取一单位时间，记所得半径为 $p$。这个选择只依赖 $v$ 与原图，未用到外端 $w$、终点 $b$ 或抽样的标记点 $x$。下文对衰减后的读数用同一字母 $E_v$ 记其连续极限。

用[终点壳](signal.md#三个比例下的上界)的 $\phi_s,I_s,Z_s$。对格点 $x$ 取随点平移的非负终点权
$$
            k_x(b)=\frac1N\phi_s((x-b)/R),\qquad
           A_x=G^J_{x k_x}/g_R,\qquad
           B_x^p=U_x^p(k_x,k_x)/(2b_R g_R).
$$
记 $B_x^1$ 为 $p=1$ 的值。以下 $s\in(0,1)$ 二进，先固定它和 $v$，令 $R\to\infty$。对任意固定紧区中的 $x/R$ 有
$$
 \begin{aligned}
      A_x&=I_s+o(1)\quad\text{一致地},\\
      B_x^1&=\alpha I_s^2+o(1)
                 \quad\text{在 }N^{-1}\text{ 计数平均绝对误差下},\\
      0\le B_x^1/I_s^2&\le C\quad(R\text{ 充分大，可依 }s).
 \end{aligned}                                                      \tag{3}
$$
前两行用[改图内的普通腿及二荷腿](response.md#内部的普通腿及二荷腿)。平移窗在固定 $s$ 时是连续紧族，可按有限个乘积窗一致逼近，用非负大窗的有界积分控制误差。最后一行的 $C$ 与 $s$ 无关。用 Ginibre 恢复全格，固定 $x$ 的完整平均可共同平移到单位窗求和，由[普通链的一访](../clock/laplace.md#输入)得到相同的 $\alpha I_s^2$，不需对两枚普通腿强加互相的间隔。

## 内层探针的相对损失趋零

对任意固定有界格胞区 $A$（以定标后的坐标给出），有
$$
  \lim_{s\downarrow0}\limsup_R
    \frac1N\sum_{x/R\in A} h_R(x)
           \frac{B_x^1-\mathbb E B_x^p}{I_s^2}=0 .                 \tag{4}
$$
先去掉 $h_R$。因 $1-E_v\le\mathcal T_R(v)$，由[根闭迹削弱 (3)](damping.md#二点和一访)，分子可用两端都按 $k_x$ 的桥上 $T_x\mathcal T_R(v)/(b_R g_R)$ 的积分支付。按 $x$ 平均后，用[所有时间标记的两次序 (2)](../process/order.md#从两个标记读出全部次序)，上极限至多
$$
       2\alpha^2 I_s
          \int_A\int G(u-y)(G k_u^{[s]})(y) v(y)\,dy\,du,
           \qquad k_u^{[s]}(b)=\phi_s(u-b).
$$
此处两端均在内区，使用完整桥的理由是其在改图上与全格的联合步列及时间律在总变差下相差 $o(1)$，见[近链比较](polynomial.md#弱极限的三个系数)。对固定 $s$ 先用共同大窗支配两个端点，时间高矩给一致可积，再恢复依第一次标记平移的两个窗权。亦可先取 $A$ 为大方盒，只用带连续上包络的上极限。

对固定 $y\ne u$ 有 $(G k_u^{[s]})(y)/I_s\to0$，因为 $I_s\to\infty$。而该比值一致有界。确实，近处用半径 $O(s)$ 球的行和 $O(s^3 G(s))$，由无纯接触时的幂下增长传给连续核；远处用轴向单调及固定倍率比较。故上述积分除以 $I_s^2$ 后趋零，由 $G$ 局部可积即可。再用 (3)、$0\le B_x^p\le B_x^1$ 及 $h_R$ 的[局部一致可积性](response.md#外端权的局部一致可积性)，得到 (4)。

## 在同一份削弱图上作三角

按定义和时间切口，格点上有
$$
 \int E_v \sum_x f(x/R)\,\frac{T_x\,\phi_s((x-b)/R)}
                                     {m_R\alpha I_s}\,d\nu_R
   =\frac1N\sum_x f(x/R)
             \frac{\mathbb E U_x^p(w,k_x)}
                  {2 b_R\bar h\alpha I_s}.
                                                                    \tag{5}
$$
左侧的写法指每个样本先对标记位置作格点和，$\mathcal T_R(\{x/R\})=T_x/m_R$。原壳读数中的权为 $f(b/R)$，改用 $f(x/R)$ 的代价在先 $R$ 后 $s$ 的极限下趋零。两点间距至多 $2s$，而在固定略大终点窗上壳读数一次矩有界。

关键是每个样本都有[同号三角 (3)](../../large-charge/collisionlimit.md#两条格点比较)，
$$
         F_{wx}^p U_x^p(k_x,k_x)
                \le 2 U_x^p(w,k_x)F_{x k_x}^p
                \le 2 U_x^p(w,k_x) g_R A_x .
$$
所有腿的半径在第一步两侧完全一致。代回 (5) 时，
$$
    \mathbb E\left[\frac{F_{wx}^p}{\bar h} B_x^p\right]
       \ge \frac{\mathbb E F_{wx}^p}{\bar h} B_x^1
                     -h_R(x)(B_x^1-\mathbb E B_x^p) .
$$
这里用了确定性的 $F_{wx}^p/\bar h\le h_R(x)$，所以无需控制在给定 $p$ 后可能异常小的外端响应。由 (3)、(4) 得
$$
             \liminf_{s\downarrow0}
                      \int E_v f(B) Z_s\,d\nu
                 \ \ge\ \tfrac12\int E_v f(B)\,d\nu .              \tag{6}
$$
右侧用同一根闭迹公式将 $\mathbb E F_{wx}^p$ 换回从 $w$ 到**终点** $x$ 的加权桥。先取固定 $s$ 的极限时，所有时间读数乘以有界连续的 $E_v$，可用原有时间矩。这一步没有要求新的 $p$ 在终点小盒内仍等于一。

## 排除全空间时间为零

令期望表示按 $f\,d\nu$ 归一。沿[均方壳平均](shell.md#一个非负的二次可积读数)取 (6) 的平均，得对任何非负连续紧支 $v$，
$$
                 \mathbb E[E_v Z]\ge\tfrac12\mathbb E E_v .
$$
用取值随 $n$ 递增、在半径 $n$ 的球上至少为 $n$ 的这种 $v_n$，由支配收敛知 $E_{v_n}$ 趋向 $\mathbf1_{\{\mathcal T=0\}}$。该事件上 $Z=0$，因而其概率为零。再由[壳信号的指示等式 (1)](signal.md)可知 $Z=1$ 几乎处处。对任意 $f$ 使用这个结论，便得 (1)、(2)。

仅排除全空间时间同时为零时，用不到三壳指示等式。需要指示等式的是进一步识别 $\lambda$ 并保证在**每个**终点邻域里都有可见时间。该证明给出全程时间的结论，仍不保证原始步列第一次入小胞与时钟下首次接近该胞同步。
