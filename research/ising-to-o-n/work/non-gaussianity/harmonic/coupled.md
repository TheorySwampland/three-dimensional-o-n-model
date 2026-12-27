# 真实后验两层的配分与随机耦合

**研究推导，待复核。** 在[全阶条件 Wick 矩](weighted.md)上，将剩余的两层内部收缩改写成附加二次权。这样给定完整历史以后也能比较[两张真层的配分](overlap.md)。行列式使用该历史处的高斯回归协方差。

## 结论

条件及记号按[给定报告的矩列](weighted.md#结论)。固定有限 $N\ge3$，三维零场最近邻单位球面，在偶周期磁化率端点先过指定周期热力学极限，再沿 $3/2<\rho<2$ 的宽二荷纪录。取任意有限步总精度至多 $TI$ 的自适应线性试验，允许预给距盒至少 $bR$ 的真面。令 $m,H$ 是相同历史处按匹配高斯先验计算的条件均值和协方差。有预给面时采用含真面预测的匹配先验。给定真实历史，独立抽取两份真实后验 $U_1,U_2$，置 $X_i=U_i-m$。

取任意固定 $1\le p<\infty$，存在 $\delta>0$ 使以下结论成立。允许在看完历史后选复数 $t$ 和任意复矩阵 $L$，满足
$$
             Q=t I+L,\qquad |t|+\|L\|_{S_3}\le\delta .
$$
定义
$$
        \mathcal R(Q)
         =\det(I-HQ H Q^{\mathsf T})^{1/2}
                  \mathbb E_P[e^{X_1^{\mathsf T} Q X_2}\mid\mathcal F].
$$
取零处为一的解析支。对任一这样的联合试验及所许耦合，有
$$
      \boxed{\quad
        \mathbb E_P\sup_Q|\mathcal R(Q)|^p\le C,\qquad
        \mathbb E_P\sup_Q|\mathcal R(Q)-1|^p
                            \longrightarrow0\quad\text{在 W 下}.
      \quad}                                                       \tag{1}
$$
第二式中 W 是原态按自身方差归一后所有磁标度极限满足 Wick 四点。两式对试验一致。常数可依赖 $p,T,b$、固定几何、模型及纪录参数。这里的 $\|\cdot\|_{S_3}$ 是 Schatten 三范数。特别可以在给定历史以后取 $tI+t^2 H(I-2tH)^{-1}$，也可取 $tI+t^2 A(I-2tA)^{-1}$，$A$ 为原始协方差。

一个实数推论是对上述两个特定耦合和 $Q=tI$，固定足够小的 $0\le t\le\delta/2$，有
$$
   \log\mathbb E_P[e^{X_1^{\mathsf T}Q X_2}\mid\mathcal F]
       =\tfrac{t^2}{2}\operatorname{tr} A^2+O_{\mathbb P}(1)
                                  \qquad\text{在 W 下}.             \tag{2}
$$
也可在同一小复域内对配分比取任意固定阶导数，保留 (1) 中的收敛。

## 改成纯跨层的 Wick 收缩

写 $\Sigma=H\oplus H$。对复矩阵用转置和双线性收缩。令
$$
      f(z)=\frac{2}{1+\sqrt{1+4z}},\qquad
      D=Q f(H Q^{\mathsf T}H Q),\qquad
      J=\begin{pmatrix}0&D\\D^{\mathsf T}&0\end{pmatrix}.
$$
以下只在零附近用幂级数。因为 $f(z)=1-z f(z)^2$，
$$
 \begin{gathered}
      D(I-H D^{\mathsf T}H D)^{-1}=Q,\\
      S=J(I+\Sigma J)^{-1}
          =\begin{pmatrix}-F_1&Q\\Q^{\mathsf T}&-F_2\end{pmatrix},
      \qquad F_1=Q H D^{\mathsf T},\qquad F_2=Q^{\mathsf T} H D .
 \end{gathered}                                                     \tag{3}
$$
第一式也可在 $H$ 可逆时先算 $H^{1/2} D H^{1/2}$，再由连续性得到一般情形。两只 $F_i$ 都对称。$H\preceq A$，$\|A\|_{S_3}\le C$，且由[条件协方差的差 (5)](weighted.md#自适应中心的代价)的矩阵界，$\|H-A\|_{\rm HS}\le C_{T,b}$。由此
$$
       \|D\|_{\rm op}+\|D-t I\|_{S_3}\le C\delta,\qquad
       \|F_i-t^2 A\|_{\rm HS}\le C_{T,b}\delta^2 .                  \tag{4}
$$
确实 $D-Q$ 的每项至少含两个 $H$，$F_1-t^2 H$ 可拆成 $L H D^{\mathsf T}+t H(D^{\mathsf T}-t I)$，每项至少两份 Schatten 三范数，第二个矩阵同理。这是允许三范数扰动的地方。

令 $Y=(X_1,X_2)$。由[配分的 Wick 展开 (6)](overlap.md#展开独立层的-wick-排序)，这里 $S(I-\Sigma S)^{-1}=J$，所以只需纯跨层收缩，
$$
 e^{Y^{\mathsf T} S Y/2}
   =\det(I+\Sigma J)^{1/2}
       \sum_{k\ge0}\frac1{k!}
          \langle {:}X_1^{\otimes k}{:}_H,\,
                    D^{\otimes k}{:}X_2^{\otimes k}{:}_H\rangle .
                                                                    \tag{5}
$$
对每份固定数值的 $Y$，可先在 $J$ 上乘标量 $z$，右边是左边除行列式后在 $z=0$ 的 Taylor 展开，$\|\Sigma J\|_{\rm op}<1$ 保证收敛。

## 恢复两份真实信号

在两层各施加附加权
$$
            \Psi_i(X_i)=\tfrac12
                         (X_i^{\mathsf T}F_i X_i-\operatorname{tr}F_i H).
$$
由 (4)，两者都符合[附加二次权](weighted.md#结论)的假设。设 $C^{P,i}$ 为相应真实条件矩列，$C^{Q,i}$ 表示高斯条件矩列，此处上标 $Q$ 指参考律。取
$$
        V_P=\sum_{k\ge0}\frac1{k!}
               \langle C^{P,1}_k,D^{\otimes k} C^{P,2}_k\rangle ,
$$
$V_Q$ 在高斯矩列上同样定义。把 $\delta$ 取到使 $\|D\|\le r/2$，$r$ 取矩列估计在 $2p$ 阶下可用的半径。(5) 乘上恢复因子再在给定历史后积分，得到
$$
  \mathbb E_P[e^{X_1^{\mathsf T}Q X_2}\mid\mathcal F]
    =\det(I+\Sigma J)^{1/2}
       e^{\operatorname{tr}((F_1+F_2)H)/2} V_P .
$$
真实后验在固定格距、固定历史后有界，可逐项积分。高斯后验下可对 $z$ 的一个固定小圆盘先积分再取 Taylor 系数，调小 $\delta$ 使该盘包含闭单位盘，因 (3)–(4) 保证高斯积分的二次型仍有余量。相应左边为 $\det(I-HQH Q^{\mathsf T})^{-1/2}$。因此
$$
                         \mathcal R(Q)=V_P/V_Q .                  \tag{6}
$$

对高斯后验，$\|H^{1/2}F_i H^{1/2}\|_{\rm HS}\le C\delta^2$，故零阶项为 $1+O(\delta^4)$，矩列的其余部分逐历史有统一的确定性范数上界，见[全阶尾](weighted.md#全阶尾)。因此 $V_Q=1+O(\delta)$，一致离零。$\|D\|\le r/2$ 还给出
$$
 \begin{aligned}
           |V_P|&\le\|C^{P,1}\|_r\|C^{P,2}\|_r,\\
           |V_P-V_Q|&\le
              \|C^{P,1}-C^{Q,1}\|_r\|C^{P,2}\|_r+
              \|C^{Q,1}\|_r\|C^{P,2}-C^{Q,2}\|_r .
 \end{aligned}
$$
由[全阶矩列 (1)–(2)](weighted.md#结论)即得 (1)。将一致于所有记录选择改成上确界只需对固定格距取有限维球中的可数稠密集，选前有限个里面的极大项，再送个数趋于无穷。所有式子都在给定记录后连续。

最后，$0\preceq A-H\preceq B_0+T C^2$，其中 $B_0$ 为真面预测协方差，$C=A-B_0$。所以 $\|A-H\|_{S_{3/2}}\le C_{T,b}$，进而 $\operatorname{tr}(A^2-H^2)$ 有界。在三个指定耦合下，迹级数中除了 $t^2\operatorname{tr}H^2/2$，各项均由至少三枚三范数因子支付，故由 (1) 得到 (2)。复域内的导数直接用 Cauchy 公式。
