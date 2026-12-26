# 薄带上的一对自旋表和每段报告漏去的方向

**研究推导，待复核。** 在[真面预测的薄带复原](../onset/noisy.md)中，若磁谱有多种质量，可以在**整张带表**上同时选两份自旋。两份表在每个线性、二次统计量上的均值完全相同，却能由弱噪声报告渐近无误地分开。下面指定一种耦合。它在每一时刻最多漏掉一个实方向。只看终局的两份候选表，补回任何一段预定总时长的漏去信息，都得足以把它们分开。可按读到的资料挑选这些时段。

## 有限维的两份表

设 $X\in\mathbb R^n$ 服从支在固定半径球面上的概率 $\rho$，$H=H(X)\in\{-1,1\}$ 是可测读数，两种值等概率。对 $\tau>0$，记
$$
      e(\tau)=\inf_{\varphi}
           \Pr_\rho\{\varphi(\sqrt\tau X+Z)\ne H\},
           \qquad Z\sim\mathcal N(0,I_n)
$$
为标准独立噪声下的最小错误率。下文 $\Phi$ 是标准一维高斯分布函数。

存在只用 $X$ 和辅助随机性的连续时间报告 $(b_s,R_s)$，初值零，滤过记为 $\mathcal F_s$。写 $\rho_s$ 为后验，$C_s=\operatorname{Cov}_s(X,X)$，$g_s=\mathbb E_s[HX]$。有
$$
 \begin{aligned}
    d\rho_s(x)&\propto e^{b_s\cdot x-x^\top R_s x/2}\,d\rho(x),
                      &\mathbb E_s H&=0,\\
    dR_s&=(I-Q_s)\,ds,&
       Q_s&\succeq0,\qquad \operatorname{tr}Q_s\le1,\qquad Q_sg_s=g_s .
 \end{aligned}                                                       \tag{1}
$$
矩阵关于时间的断言均为几乎处处。尤其 $g_s\ne0$ 时 $Q_s$ 正是向该方向的正交投影。给定 $\mathcal F_\infty$ 后有两份不同的表 $x^+,x^-$，分别满足 $H(x^\pm)=\pm1$，且
$$
 \boxed{\quad
       \rho_\infty=\tfrac12(\delta_{x^+}+\delta_{x^-}),\qquad
         w=(x^+-x^-)/2=g_\infty,\qquad C_\infty=ww^\top .
       \quad}                                                       \tag{2}
$$
故 $x^\pm$ 各自的边缘就是 $\rho$ 给定 $H=\pm1$ 的律。两个表只在终局同时给出，有限时刻用的 $g_s$ 并未预读 $w$。

任取 $\{0,1\}$ 值的可预测过程 $a_s$，要求 $\int_0^\infty a_s ds=\tau$ 几乎处处。则
$$
 \boxed{\qquad
     \mathbb E\,\Phi\left(-\sqrt{\int_0^\infty a_s w^\top Q_s w\,ds}\right)
              \le e(\tau).
       \qquad}                                                       \tag{3}
$$
特别地，若一列试验的 $e(\tau)\to0$，积分必须依概率趋于无穷，且对此类选择一致。还可在不读终局的情况下直接限制 $C_s$。任取 $B,L>0$，有
$$
 \boxed{\quad
 \Pr\left\{\int_0^\infty
      \mathbf1_{\{\tau\operatorname{tr}(Q_s C_s)\le B\}} ds>\tau\right\}
       \le \frac{e(\tau)}{\Phi(-\sqrt L)}+\frac BL .
       \quad}                                                       \tag{4}
$$
故在上述列上，每个固定 $B$ 的左边趋零。只要 $g_s\ne0$，该式用到的量就是 $\tau\,g_s^\top C_s g_s/|g_s|^2$。在 $g_s=0$ 处，$\operatorname{tr}(Q_s C_s)\le\|C_s\|_{\rm op}$ 仍然成立。

### 保持符号均值

采用[逐点直线报告的正则化](../cascade/tangentline.md#软投影和极限)，改为对全表只取一次投影。先令
$$
         Q_s^\epsilon=\frac{v_s v_s^\top}{\epsilon+|v_s|^2},
          \qquad v_s=\operatorname{Cov}_s(X,H),\qquad
              D_s^\epsilon=I-Q_s^\epsilon .
$$
用 (1) 的指数密度定义系数，解
$$
       db_s=D_s^\epsilon X\,ds+(D_s^\epsilon)^{1/2}dB_s,\qquad
       dR_s=D_s^\epsilon ds
$$
其中 $B$ 是独立于 $X$ 的标准布朗运动。固定 $\epsilon>0$ 时系数局部 Lipschitz 且有界，因为 $X$ 有界，后验所用积分即使有 $H$ 因子仍是参数的光滑函数。由有界漂移的似然公式，后验确为 (1) 的密度。$H$ 的预测鞅括号率 $v_s^\top D_s^\epsilon v_s\le\epsilon$。

在一切有限时段上取 $\epsilon\downarrow0$ 的共同弱极限。紧性、指数后验及预测鞅的括号传递同所引证明。具体地，用任一有界连续的 $X$ 读数和有限个过去时刻的有界连续测试传递似然等式，再用单调类延拓到 $H$。$H$ 的后验作为 $(b,R)$ 的连续函数，其二次均值趋零，故极限中 $\mathbb E_s H=0$。积分 $\int v_s^\top dR_s v_s$ 由 $R$ 的一致变差界传递，故 $Q_s g_s=g_s$。可对 $R$ 取向后差商极限得到可预测版本。给定 $X$ 后的噪声鞅也传递，即在含 $X$ 的扩大滤过中
$$
       N_s=b_s-R_s X \text{ 是连续鞅},\qquad
                        d[N]_s=dR_s .
$$
该项用原方程的鞅和二阶鞅等式即可，固定时段上有一致的四阶矩界。

由 $X$ 的预测鞅括号，
$$
        \mathbb E\int_0^\infty
              \operatorname{tr}(C_s(I-Q_s)C_s)\,ds
                    \le \operatorname{tr} C_0 .
$$
被积函数至少为 $C_s$ 除最大一枚外的全部特征值平方和，而 $C_s\to C_\infty$ 几乎处处，故 $C_\infty$ 至多秩一。终局后验在仿射直线上，又必须留在原球面。因 $H$ 是 $X$ 的函数且终局仍等概率，直线只可交出两个点，各付一半，即 (2)。

### 补回一份普通噪声

写 $A=\int a_s Q_s\,ds$，给定 $X,\mathcal F_\infty$ 再独立取
$$
       Y'\sim\mathcal N(A X,A),\qquad Y=\int a_s db_s+Y' .
$$
则 $Y$ 给定 $X$ 的律是 $\mathcal N(\tau X,\tau I)$。事实上 $\int a_s dN_s$ 的括号为 $\tau I-A$。对任意实列 $k$，由复指数鞅
$$
   \mathbb E\!\left[
      \exp\left(\mathrm i k\cdot\int a_s dN_s+
                        \tfrac12 k^\top(\tau I-A)k\right)
             \ \middle|\ X\right]=1 .
$$
括号有确定上界，积分可直到无穷。乘上补入噪声的特征函数即得所述律。这里没有把给定随机 $A$ 后的原鞅积分当作高斯。

只给 $Y$ 时最小错误率为 $e(\tau)$。再给 $\mathcal F_\infty$ 时，已知部分可减掉，只须从 $Y'$ 识别等概率的 $x^\pm$。两个高斯的均值差为 $2Aw$，在 $A$ 的像中白化得到错误率 $\Phi(-\sqrt{w^\top Aw})$。增加资料只会减小错误率，得到 (3)。

又由全协方差分解 $\mathbb E_s ww^\top\preceq C_s$。取 $a_s$ 只在 (4) 的小值时段累计，达到 $\tau$ 即停。若到确定时间 $T$ 尚不足，就在 $T$ 以后连续读满所余时长。小值时段上的积分均值至多为 $B$。若 $T$ 以前已读满，则 $w^\top Aw$ 只含这一项，故同时要求它大于 $L$ 的概率至多为 $B/L$。要求 $w^\top Aw\le L$ 的概率在 (3) 下至多为 $e(\tau)/\Phi(-\sqrt L)$。送 $T\to\infty$ 得 (4)。

## 用在薄带

采用[薄带复原](../onset/noisy.md#同时消去带内任意线性读数)的三维零场最近邻单位球面模型、固定有限整数 $N\ge3$、偶周期磁化率端点的热力学极限态、W 和 $3/2<\rho<2$ 宽二荷纪录。按该页取 $d=\lfloor R/\log R\rfloor$，$A=M=\log R$，带内全部坐标组成 $X=\mathbf X_S$，取 $\tau=A/d$。用 $\mathbb E_0$ 表该临界态，$U$ 为正侧磁窗，$m$ 为真面预测，$\Pi_S U$ 为向带片上全部磁坐标作线性投影。

若谱有至少两种质量，记 $\Delta=\mathcal B-\mathcal L>0$。取
$$
         D=\mathbb E_0[U\mid X]-\Pi_S U,\qquad
         d\rho(X)=\frac{|D|}{\mathbb E_0 |D|}\,d\Pr_0(X),
               \qquad H=\operatorname{sgn}D .
$$
由[整带预测和噪声复原](../onset/noisy.md#平方误差及导数)，给出 $X$ 时的预测在二次均值中与 $m$ 相差 $o(1)$。确实更精确的整带预测与 $m$ 相差 $o(1)$，而仅用含噪的带片就可复原 $m$。按[薄带线性预测](../schur/strip.md#结论)及固定面窗逼近，$\Pi_S U$ 与 $\Pi_P U$ 在二次均值中亦相差 $o(1)$。因此
$$
       D\Longrightarrow\mathcal N(0,\Delta),\qquad
       \mathbb E_0 D^2\to\Delta,\qquad
       \mathbb E_0|D|\to\sqrt{2\Delta/\pi}.
$$
零场反号对称使 $D$ 为奇函数。精确正交性给出
$$
      \mathbb E_\rho H=0,\quad
      \mathbb E_\rho HX=0,\quad
      \mathbb E_\rho H X X^\top=0 .
$$
故 (2) 的两份表均值和二次矩逐项相同，各自相对于原带表的密度有一致二阶矩界。还逐点有 $(x_i^++x_i^-)\cdot w_i=0$，因为每点模长固定。

在 $\Pr_0$ 下，只用 $\sqrt\tau X+Z$ 的某一读数 $\widehat D$ 有 $\mathbb E_0|\widehat D-D|^2=o(1)$。用上述噪声预测减去[确定线性读数](../overlap/filter.md#真面上的预测)即可。则在 $\rho$ 下，
$$
             e(\tau)\le
       \frac{\mathbb E_0[|D|\mathbf1_{\{H\ne\operatorname{sgn}\widehat D\}}]}
            {\mathbb E_0 |D|}
         \le\frac{\mathbb E_0|\widehat D-D|}{\mathbb E_0 |D|}=o(1).
$$
因此 (3)、(4) 必须有上述发散及小值时长限制。特别地 $\tau |w|^2\to\infty$ 依概率成立，因 $Q_s\preceq I$。在开始时 $g_0=0$，且 $\operatorname{Cov}_\rho(HX,X)=0$。尚须排除在此初值下，后验很快出现、随后长期保持 (4) 要求的大方向方差。这里没有把一个依赖报告的方向当成预定的线性磁窗。
