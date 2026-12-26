# 首达当前图的全色报告密度与活动腿的横向后验

**研究推导，待复核。** 使用[首达后的端点列](column.md#两种试验)和[当前图二次修正 (1)](defect.md#结论)的三维最近邻零场球面、任意固定有限 $N\ge3$、偶周期磁化率端点及该温度的周期热力学极限、W、可积二荷纪录。以下仍先给定到达分界面的一份真前缀。$Y$ 只读与分界保持正相对间隙的未动侧盒。$K$ 为初图单色协方差，$f$ 是盒上常数正列，$a$ 为活动点 $X$ 到 $f$ 的当前图二点，$p=p(0)$ 是端点列，$p^{\mathsf T} f=1$。用 $d$ 表本次前缀的二次修正系数。$a,p,d$ 均在观测以前确定。

## 结论

在当前图抽自旋，读 $r$ 根实轴的整盒布朗报告 $O_t=tY+B_t$，只给出所读轴，$t>0$ 为任意固定常数。以 $\mathbb P$ 表实际试验，$\mathbb G$ 表保留同一前缀边缘、把报告改成初图匹配高斯后的试验。置
$$
    z_\alpha=p^{\mathsf T}(I+tK)^{-1}O_t^\alpha,\qquad
    \ell=t\,p^{\mathsf T}(I+tK)^{-1}p,\qquad
    W_t=1+\tfrac d2\big(|z|^2-r\ell\big).
$$
$r$ 可取 $N$。给定前缀后，
$$
  \boxed{\quad
      \int\left|
         \frac{d\mathbb P(O_t\mid\omega)}{d\mathbb G(O_t\mid\omega)}
                       -W_t\right|\,d\mathbb G(O_t\mid\omega)
                 \ \longrightarrow0 \qquad\text{依前缀概率}.
       \quad}                                                       \tag{1}
$$
在前缀概率趋一的事件上 $W_t$ 有确定正下界，积分为一。余下前缀若将它改为一，则 (1) 也在平均下成立。可先作全色整盒报告再以共同核模拟任意总精度至多 $t I$ 的试验，此时比较密度为报告核下 $W_t$ 的高斯条件期望。

若 $r<N$，则对任一已读实轴 $\alpha$，还有
$$
  \boxed{\qquad
     \frac{a_t}{a}=\frac1{W_t}+o_{\Pr}(1),\qquad
     \frac{\langle X^\alpha\rangle_{q,t}}{a}
                        =\frac{z_\alpha}{W_t}+o_{\Pr}(1).
       \qquad}                                                       \tag{2}
$$
$a_t$ 用一根未读轴计算当前后验中的二点，$q$ 是首达时的余图。误差可按当前图 $\mathbb P$ 或[完成桥的末图试验](column.md#两种试验) $\mathbb Q$ 计。分母 $W_t$ 在稀少前缀上按前文改为一。特别三、四分量由 $d\to0$ 得普通高斯得分。以下不把 (2) 中的活动点预测直接推广到读完全部轴。

## 全色报告的传递

任一给定前缀在 $\mathbb G$ 下，$z$ 为协方差 $\ell I_r$ 的中心高斯，所以 $W_t$ 的均值为一。由[二次型限制 (2)](defect.md#结论)，
$$
                \tfrac N2 d\ell
          \le \frac{t\|K\|_{\rm op}}{1+t\|K\|_{\rm op}}+o_{\Pr}(1).
$$
这是将限制以 $\sqrt{t}(I+tK)^{-1/2}$ 作合同后取算子范数。故在前缀概率趋一的事件上可取统一正下界，且 $W_t$ 在比较高斯下有统一的各固定阶矩。以下各个固定精度都可以先限制在这种前缀上。

对 $r<N$ 的报告，[端点列 (2) 及两种历史概率](column.md#两种历史概率)给出 $\mathbb P$ 相对 $\mathbb Q$ 一致绝对连续。后者由[首达末图全色报告 (7)](prefix.md#全部实色)对保留前缀的纯噪声有一致正矩。故 $\mathbb P$ 对该纯噪声一致绝对连续，任意增强的固定精度也如此。由[只截信号的合并](trim.md#结论)，此结论传到 $r=N$。在这步中信号是**同一**当前图的 $Y$，按不同试验选择不报告的轴。纯噪声相对 $\mathbb G$ 也有一致的二阶密度矩，由 $\|K\|_{\rm F}\lesssim1$ 逐特征值计算。于是对每个固定精度都有 $\mathbb P$ 相对 $\mathbb G$ 一致绝对连续。

为证明 (1) 先在 $t'>t$ 读，取高斯参考密度 $W_{t'}$。其降精度投影恰为 $W_t$，因为 $z$ 是 $\mathbb G$ 下协方差 $\ell I_r$ 的高斯鞅。此处用完整的布朗历史作共同核，或只用终时充分统计量，两者等价。对白化以前的测试列 $u$，在 $H_{t'}=O_{t'}/\sqrt{t'}$ 上有
$$
    \mathbb E_{\mathbb G}
      [W_{t'} e^{u\cdot H_{t'}-|u|^2/2}\mid\omega]
        =\left(1+\tfrac{dt'}2\sum_\alpha(p^{\mathsf T}u^\alpha)^2\right)
                 \exp\big(\tfrac{t'}2\mathcal K(u)\big) .
$$
由[全位置矩 (1)](defect.md#结论)，与实际生成函数之差的每个固定阶系数张量二范数依前缀概率趋零。报告的白化矩阵为收缩，乘上固定阶高斯补偿只用到 $t'\|K\|_{\rm F}$。因此在 $\mathbb G$ 下固定次、条件二次均值至多一的多项式，两种积分的差依前缀概率一致趋零。该结论也能用于多项式的平方，由高斯定阶四次矩界即可。

在 $t$ 任取有界联合检验，按[降精度的截断](far.md#先在完整报告下比较)提到 $t'$，逐份按 $\mathbb G$ 截到 $m$ 阶。余量在 $\mathbb G$ 下二次均值至多 $c^{m+1}$，$c<1$，故在 $\mathbb P$ 下按先格距后 $m$ 的次序依概率趋零。另一方面截断在 $\mathbb P$ 下的条件二次矩依前缀概率有界，界可取与 $m$ 无关。为见最后一点，写截断为 $J=\sum_{j\le m}J_j$，按次数正交分解，各项在 $\mathbb G$ 条件二范数至多 $c^j$。用一维标准 Hermite 递推于 $z_\alpha$ 方向，乘上 $\sqrt d\,z_\alpha$ 后的二范数至多 $2\sqrt{d\ell(j+1)}\,c^j$。因 $d\ell$ 有界，求和给 $\mathbb E_{\mathbb G}[W_{t'}J^2\mid\omega]\le C$。由对平方的定阶比较，对每个固定 $m$，忽略趋于零的前缀概率后，$\mathbb P$ 的条件二次矩至多 $C+1$。于是在这些前缀上对余量作 Cauchy，余下前缀只对原有界检验付其概率。先用多项式比较，再放开截断，即得 (1)。等价地可对每份前缀取密度差的符号作检验。

## 活动点和报告的散度

取 $r<N$。在 $\mathbb Q$ 下报告和 $\mathbb G$ 依总变差接近，故 (1) 给
$d\mathbb P/d\mathbb Q=W_t+o_{\Pr}(1)$，这里都指带前缀的报告律。确实两密度相对 $\mathbb G$ 分别离 $W_t,1$ 的一次均值趋零，且 $W_t$ 紧。由[两种密度 (1)](column.md#两种试验)即得 (2) 首式。

以下所有微分都固定前缀，变量为报告终值 $O=O_t$。令 $q_*(O)$ 为 $\mathbb Q$ 下报告相对 Lebesgue 的密度，$m_*(O)$ 为相应的末图信号后验均值。定义向量场的散度
$$
        \delta_* v=-\operatorname{div} v-v\cdot\nabla\log q_*,
                 \qquad \nabla\log q_*=m_*(O)-O/t .
$$
在第 $\alpha$ 轴嵌入端点列 $p(t)$，其余轴补零，得 $v(t)$。则有精确式
$$
             \langle X^\alpha\rangle_{q,t}/a_t
                                         = t\,\delta_* v(t).       \tag{3}
$$
确实对任一光滑紧支 $\phi(O)$，先在当前图空轴 $e$ 和第 $\alpha$ 轴间作共同旋转，作用在 $X^e\phi(O)$ 的均值上，噪声固定。于是
$$
           \mathbb E_{\mathbb P} X^\alpha\phi(O)
              =t\sum_i\mathbb E_{\mathbb P}
                                  X^e Y_i^e\,\partial_{O_i^\alpha}\phi(O)
              =t a\,\mathbb E_{\mathbb Q} v(t)\cdot\nabla\phi(O).
$$
这里均以给定前缀为条件，末步用 (1) 对应的标记密度。移项即得。

## 去掉随机列的导数迹

下证在固定 $t$ 有
$$
             \|p(t)-p\|+\|\nabla p(t)\|_{\rm F}
                         \longrightarrow0\quad\text{依 }\mathbb Q
                         \text{ 概率}.                              \tag{4}
$$
第一项由[端点列 (2)](column.md#结论)。设 $m_i$ 是在同一末图试验额外给出真实终点 $i$ 的信号均值，则由报告密度求导，
$$
      \nabla p_i(t)=p_i(t)(m_i-m_*),\qquad
      \mathbb E_{\mathbb Q}\sum_i f_i p_i(t)\|m_i-m_*\|^2=o(1).
$$
后一式用[保留真端的后验矩](prefix.md#从二阶到整个报告)，比较高斯量不依赖终点。故在 $p_i(t)\le L/\sqrt n$ 的行上，导数平方和至多为 $L$ 乘这个小量的被积函数。在余行 $S$，有
$$
               \lim_{L\to\infty}\limsup_R
               \Pr_{\mathbb Q}\{\|\mathbf1_S p(t)\|>\epsilon\}=0
                                     \qquad(\epsilon>0),
$$
由第一项和[初始端点列的上确界](defect.md#端点列的空间上确界)。对[三角估计 (8)](column.md#升到列的二次积分)的逐行右端在 $S$ 求和，至多为
$$
          C\|G(t)\|_{\rm F}
              \big(\|\mathbf1_S p(t)\|\|p(t)\|
                     +\|\mathbf1_S p(t)\|^2\|p(t)\|\big).
$$
常数可依赖 $\|f\|$。由已得紧性，证明 (4)。

仅由 (4) 逐点控制不了散度的迹。对任意光滑向量场 $v$，两次分部积分给
$$
 \begin{aligned}
     \mathbb E_{\mathbb Q}|\delta_* v|^2
       &=\mathbb E_{\mathbb Q}\left[
          \sum_{i,j}(\partial_i v_j)(\partial_j v_i)
                      - v^{\mathsf T}\nabla^2\log q_*\,v\right] \\
       &\le\mathbb E_{\mathbb Q}
                          \left[\|\nabla v\|_{\rm F}^2+t^{-1}\|v\|^2\right].
 \end{aligned}                                                       \tag{5}
$$
因 $-\nabla^2\log q_*=I/t-\operatorname{Cov}_{\mathbb Q}(Y\mid O,\omega)$，不需后验对数凹。每张有限图上可先用紧支截断，以下向量场及其导数在固定格距均有界。

给 $v(t)-v(0)$ 乘上关于 $\|p(t)\|$ 的光滑截断，在 $M$ 内为一，$2M$ 外为零，再乘 $\mathbf1_{\{\|p\|\le M\}}$。$v(0)$ 表嵌入后的初始列。在该范围内由[两条有限图估计 (4)–(5)](column.md#两条有限图估计)有
$\|G(t)\|_{\rm F}\le C_M\|A_t\|_{\rm F}$，这里 $A_t$ 是末图空轴二阶矩阵，按该处证明把共同的矩阵倍数提出即可。于是由逐行三角界，截断后的导数二范数平方至多 $C_M\|A_t\|_{\rm F}$，具有一致的二次矩界。由 (4)、(5)，该截断场的散度在二次均值趋零。放开 $M$，得 $\delta_* v(t)-\delta_* v(0)\to0$ 依概率。

最后
$$
             t\,\delta_*v(0)=p^{\mathsf T}(O_t^\alpha-t m_*^\alpha)
                                        =z_\alpha+o_{\Pr}(1)
$$
由末图高斯预测及初始列的紧性。代入 (3)，用两种历史概率的相互一致绝对连续性及 (2) 首式，完成活动腿的预测。
