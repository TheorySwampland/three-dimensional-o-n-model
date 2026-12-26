# 降低单点报告精度时任意原样本上的温度增益

研究推导，待复核。任意固定有限 $N\ge2$，一根或两根活动轴，至少一根垂直轴。接续[真实输入的温度增益](channel.md)。这里允许原样本是任意确定性自旋表，比较对各张原样本分别成立。办法是在较小逆温端多读一些独立的单点报告。其精度下降恰好能抵消本点真实信号的导数。

## 报告和重抽

在三维最近邻偶周期或全格中取任意有限盒 $B$，也可取全周期。每处原样本 $s_i=(x_i,u_i)$ 的活动块有 $p\in\{1,2\}$ 根轴，垂直块有 $k=N-p\ge1$ 根轴。固定原样本，在所有接触 $B$ 的边上取独立标准 $k$ 维高斯向量 $\xi_{ij}$，在各点再取独立标准高斯向量 $\zeta_i$，两族独立。取 $t>0,\ r_i\ge0$，形成报告场
$$
     Y_i=t\left(6u_i+\sum_{j\sim i}u_j\right)
         +\sqrt t\sum_{j\sim i}\xi_{ij}
         +r_i u_i+\sqrt{r_i}\zeta_i,\qquad H_i=|Y_i|.
$$
新增的报告在 $r_i>0$ 时即读 $u_i+\zeta_i/\sqrt{r_i}$，$r_i=0$ 时不读。

为计算给定报告的活动核，在 $B$ 内新取球面乘积先验，坐标写成 $(X_i,U_i)$，$S_i=\sqrt{w_i} X_i$。作用为
$$
       \mathcal A(S)+\sum_i
            \left[3|S_i|^2+\tfrac12 r_i|X_i|^2+Y_i\cdot U_i\right].
                                                                    \tag{1}
$$
$\mathcal A$ 和测试为[标量或平面的非负系数单项式和](channel.md#两个温度与一个辅助参数)，允许非负场。记测试的条件均值为 $F(w,r,H)$。在 $w_i=t$、$\mathcal A=\sum_{ij\subset B}S_i\cdot S_j$ 时，(1) 是按 $t$ 及上述报告作更新的自由盒条件核。新增报告的似然贡献 $-r_i|U_i|^2/2$，这解释了 $|X_i|^2$ 的正号。在全周期上并保留全部边时，按此步骤重抽整根自旋给出对真实 $t$ 律可逆的更新。

## 结论

置 $c=1/5000$，点号表示对 $\log t$ 求导。在任一满足
$$
     0<t\le0.255N,\qquad w_i\ge t-10^{-5},\qquad w_i>0,
                    \qquad r_i\ge0
$$
的温度段上，取
$$
            \dot w_i\ge(1-c)w_i,\qquad
            \dot r_i=r_i/2-3t .
$$
例如以 $T$ 为右端，可令 $r_i=(6+\rho_i)\sqrt{Tt}-6t$，$\rho_i\ge0$ 任意。对每张给定的原自旋表，
$$
                \boxed{\qquad
          \frac{d}{d\log t}\mathbb E_{\xi,\zeta} F(w,r,H)\ge0 .
                         \qquad}                                    \tag{2}
$$
还允许原样本在温度段上按确定的可微曲线改变，只需对每个 $i\in B$ 有
$$
             \left|(6t+r_i)\dot u_i+
                          t\sum_{j\sim i}\dot u_j\right|
                                        \le 10^{-5}(N-1).           \tag{3}
$$
比较只用这些输入的垂直坐标。活动坐标可任意改变。各处 $w_i$ 的实际增速若取 $\dot w_i=w_i$，则 (2) 右端还可换成 $c\sum_i\mathbb E W_i$，其中 $W_i=\partial_{\log w_i}F$ 保持 $r,H$ 不变。

特别从 $b<T$ 升温度参数，令 $w_i(T)=T,\ r_i(T)=0$，取两条微分式的等号，则 $w_i(b)=b(T/b)^c>b$，$r_i(b)=6(\sqrt{bT}-b)$。两端的报告精度不同，但早端额外报告仍是对 $b$ 抽出的原样本作真实观测，保持 $w_i=b$ 时的重抽仍保留原律。若 $N=3,\ b\in\mathcal D_3,\ m_*(b)=0$，由[强侧磁化](order.md#结论)及[中间核与原记录](detector.md#中间核与原记录)即得终端正边界磁化的 $c_b(T-b)^{A_b}$ 下界。这里如同固定高斯记录的比较，先把早端外活动尺度取 $\sqrt b$，各边增益至少为 $\sqrt{b w_i(b)}-b$。在同温条件振幅律中新增的 $e^{r_i|X_i|^2/2}$ 是公共单点因子，不影响格条件或比值单调。故即使把原样本从 $b$ 沿 (3) 移动到终端再作通常的边报告，也有这个结论。尚未给出把两份真实温度律按 (3) 联系起来的构造。

## 单点分部

记 $d_i=-\partial_{H_i} F$，$C_i$ 为测试与 $|X_i|^2$ 在 (1) 中的协方差，$\widehat Y_i=Y_i/H_i$，$\widehat m_i=\langle U_i\cdot\widehat Y_i\rangle$。由单点方差比较及正关联，
$$
             W_i,C_i\ge0,\qquad 0\le d_i\le\Delta_N(H_i) W_i ,
                 \qquad \partial_{r_i} F=C_i/2
$$
最后一式保持 $w,H$ 不变。$F$ 对 $Y_i$ 是光滑的径向函数，零点处可连续解释梯度。按 $Y_i$ 作二次场微分得
$$
       \Delta_{Y_i}F
        =\operatorname{Cov}\big(\text{测试},|U_i|^2\big)
                       -2\langle U_i\rangle\cdot\nabla_{Y_i}F
        =-C_i+2\widehat m_i d_i .                                   \tag{4}
$$

先固定原样本。令 $\alpha_i=\dot r_i-r_i$。若暂令 $r_i$ 与 $t$ 成正比，则
$$
            \dot Y_i=\tfrac12
              \left[Y_i+(6t+r_i)u_i+t\sum_{j\sim i}u_j\right].
$$
实际微分还要加上 $\alpha_i(u_i+\zeta_i/(2\sqrt{r_i}))$。只对 $\zeta_i$ 分部，由 (4)，这项对平均导数的贡献为
$$
     \alpha_i\mathbb E\left[
             (\widehat m_i-\widehat Y_i\cdot u_i)d_i-C_i/2\right].
$$
连同 (1) 中 $\dot r_i C_i/2$，余下的协方差项是非负的 $r_i C_i/2$。代入 $\alpha_i=-(6t+r_i)/2$，得到精确等式
$$
 \begin{aligned}
    \frac{d}{d\log t}\mathbb E F
        =\mathbb E\sum_i\bigg[
          &\frac{\dot w_i}{w_i}W_i+
             \frac{r_i}2(C_i-\widehat m_i d_i)\\
          &-\frac12\left(H_i+
                 t\widehat Y_i\cdot\sum_{j\sim i}u_j+
                            6t\widehat m_i\right)d_i\bigg].
 \end{aligned}                                                       \tag{5}
$$

先在 $r_i>0$ 下计算，端点用连续性。有限维数和紧自旋保证各积分分部及微分合法。

## 剩余的单点项

有
$$
                          C_i\ge\widehat m_i d_i .                  \tag{6}
$$
确实在 (1) 中记 $v=|U_i|^2$，$g(v)=\sqrt v\,m_k(H_i\sqrt v)$，于是 $\widehat m_i=\langle g(v)\rangle$。给定 $v$ 后，垂直方向条件均值为 $g(v)\widehat Y_i$。测试的条件均值随 $v$ 不增，因为本点的活动半径 $\sqrt{1-v}$ 下降，在给定半径下本点只剩公平符号或均匀圆周先验，故由单项式比较即得。函数
$$
                    a(v)=v-\widehat m_i g(v)
$$
是凸的。事实上 $m_k(z)/z$ 是非负简单分式和常数的局部一致极限，见[球面连分式](../../../ising-to-o-n/work/phase-diagram/signal.md#得分至多先降后升)，故 $g$ 凹。又 $a(0)=0$，$\langle a(v)\rangle=\langle v\rangle-\widehat m_i^2\ge0$。因而 $a-\langle a\rangle$ 至多由负变正一次，与测试条件均值的协方差非正。这正是 (6)。

最后，给定其余各点的自旋时，本点的场或相互作用可能带负号。因此先固定全部活动半径，对活动角作全图角积分。所得配分随各活动半径增加。确实实标量按符号展开，平面按 Fourier 展开，只有非负系数。故在本点只保留 $3w_i|X_i|^2$ 的单点作用计算垂直均值给出上界。由[单点均值](channel.md#先在一处控制后验均值)，
$$
          \widehat m_i\le M_N(H_i,w_i)
                        \le M_N(H_i,t)+3\cdot10^{-5}.
$$
其中 $M_N$ 关于第二参数递减，导数绝对值至多三。将此及 $|\sum_{j\sim i}u_j|\le6$ 代入 (5)，由[单点不等式 (5)](channel.md#先在一处控制后验均值)及其证明中 $b=t$ 时的 $1/2000$ 余量，括号项对 $W_i$ 的损失至多为
$$
            1-1/2000+9\cdot10^{-5}t\,\Delta_N(H_i).
$$
若输入表改变，(5) 另有
$$
      -\mathbb E\sum_i \widehat Y_i\cdot
                 \left[(6t+r_i)\dot u_i+t\sum_{j\sim i}\dot u_j\right]d_i .
$$
由 (3)、$t\le0.255N$ 及 $\Delta_N\le 2/(N-1)$，合计损失仍小于 $(1-c)\sum_i\mathbb E W_i$，这就证明了 (2)。
