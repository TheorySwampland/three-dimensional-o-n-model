# 左端热密度的精确小磁源系数

**研究定理，推导待复核。** 原 GG 任意质量位移 $t$，包括所有热折点。$G$ 为保持全部真实磁通周期的每物理体积磁压强，$c_e=e/(2\pi)$。用[热磁共同极限](parabola.md#热密度截面)的 $r_\pm=P'_\pm(t),\lambda_t$。记 $\sigma_\pm=c_e^2 w_{t\pm}$，右边是**先取单侧连续真空，再读出零质量原子**。它们不按质量参数的邻近留数定义。

## 结论

有
$$
      \boxed{\qquad
              \lambda_t(r_-)=\sigma_-,\qquad
              \lambda_t(r_+)=\sigma_+ .
              \qquad}                                              \tag{1}
$$
右端已有[无源留数的识别](../guard/equality.md#结论)。左端是在热折点也成立的新结论。更具体地，取 $\Delta\downarrow0,\ a>0$ 且 $a^2=o(\Delta)$。对任一单位向量 $n$，
$$
          \limsup_{\Delta\downarrow0}
                 \frac{2G(t-\Delta,a n)}{a^2}\le \sigma_- .
                                                                    \tag{2}
$$
若同时
$$
            P(t-\Delta)-P(t)+\Delta r_-=o(a^2),
$$
则 (2) 中极限存在且取等。此种取法总存在，因左侧为 $o(\Delta)$。相应小磁密度结论由末节给出。

## 折叠后保留标量模长

由旋转对称可取 $n=e_1$。在有限环面用[物理反射调制](../guard/folding.md#结论)，取固定 $K,\lambda>0$，源幅为 $a$。质量取 $t-\Delta$，无源周期律记为 $P$。以 $V$ 表物理体积，$h$ 是停止高度。按[内盒 $Q$ 和大胞](rawbox.md)取 $L=d5^{A_0h},\ R=L+80d$，立方大胞按边长 $R$ 铺满环面。选 $d$ 胞内部光滑窗 $0\le\psi\le1$，关于各中面对称，$d^{-3/2}\|1-\psi\|_2\le\delta$。

由[反射表截断 (3)–(4)](../guard/equality.md#用固定物理盒作上界)，$G(t-\Delta,a e_1)/a^2$ 不超过下式的先体积后细度的上极限加 $C(\delta+\gamma(K,\lambda)+\sqrt{d/R})$，
$$
          \left\langle
            \frac1{a^2 V}\log E_P
                \exp\left(a c_e\sum_A b_A^\mathsf T Y_A\right)
          \right\rangle .
                                                                    \tag{3}
$$
这里 $A_0$ 是固定的放大指数，$A$ 在求和中指大胞，$Y_A$ 是[开盒条件方差](coldtrace.md)所用的向量，坐标为 $Q_A$ 内每只 $d$ 盒的 $Y_N(e_j\psi_i)$。$b_A$ 是在相应小胞中心附近读取的反射表，各分量绝对值至多一，尖括号表示对表格求期望。$\lim_{K\to\infty}\limsup_{\lambda\downarrow0}\gamma(K,\lambda)=0$。本页仅把边带的固定宽度从 $20d$ 改成 $40d$。格面反射的中心及测试取样若相差固定格步，固定 $h$ 后由反射表的物理二点连续性及光滑窗的二阶范数逼近，误差在送格距时消失。

在每个大胞固定内盒模长 $\rho_A$，按[条件开盒上界 (2)](coldtrace.md#固定内区模长的开盒序)后展开各因子的对数到二阶，
$$
      \log E_{D_A}[e^{a c_e b_A^\mathsf T Y_A}\mid \rho_A]
          \le a^2 f_{b_A}(\rho_A)+O_h(a^4),\qquad
           f_b(\rho)=\tfrac12 c_e^2 b^\mathsf T C_D(\rho)b .
$$
余项在固定 $h$ 下与 $N$、模长无关，由同一条件次高斯上界和反号对称即得。特别 $0\le f_b\le C R^3$ 且随模长逐站不增。再对原 $P$ 的模长积分，此时尚未丢掉不同大胞之间的联系。

对各胞非负字母 $\exp(a^2 f_{b_A})$ 用[真实周期棋盘](../bound/chess.md#带实面源的棋盘)，它只读内盒模长。把一枚大胞按反射复制得到的乘积记作 $\exp(a^2 S_b)$，每份 $b$ 都先按本胞反射回同一基准大胞，包括向量的轴向量符号。亦即 $S_b$ 是同一 $f_b$ 按径向自变量的反射在全环面的和。令 $\beta$ 是随机取反射表，再等概率取一枚大胞所得基准方向 $b$ 的分布。于是 (3) 至多
$$
           \int\frac{\log E_P e^{a^2 S_b}}{a^2 V}\,d\beta(b)
                                       +O_h(a^2).                   \tag{4}
$$

## 用同一份模长律平均所有表格

若对 (4) 每个 $b$ 各取一份倾斜，开盒的协方差将随 $b$ 改变，一般不能再用表格的二点谱。以下先合并到同一份模长律。固定一个只依赖 $h$ 的正整数 $m$，由 $\beta$ 独立抽取 $b_1,\ldots,b_m$。由径向 FKG，
$$
       \sum_{k=1}^m\log E_P e^{a^2 S_{b_k}}
                        \le \log E_P e^{a^2\sum_k S_{b_k}}
                        \le a^2 E_{\mathbb R}\sum_k S_{b_k}.
$$
$\mathbb R$ 为按中项改权归一所得原环面律。最后一步由相对熵非负。此处 $g_A=a^2\sum_k f_{b_k}$ 正好满足[左端迹界 (1)](coldtrace.md#结论)的条件，$\xi=a^2=o(\Delta)$。

写 $C=E_{\mathbb R} C_D(\rho)$、$M=\int b b^\mathsf T\,d\beta(b)$，$Z_h=3(L/d)^3$ 是矩阵维数。上式除以 $m a^2 V$ 再取样本平均，用反射对称，(4) 的积分项至多
$$
       \frac{c_e^2}{2R^3}\,\mathbb E\operatorname{tr}
                 \left(C\,\frac1m\sum_k b_k b_k^\mathsf T\right)
         \le \frac{c_e^2}{2R^3}\,\mathbb E\operatorname{tr}(C M)
                     +O\left(\frac{Z_h^{3/2}}{R^3\sqrt m}\right).
                                                                    \tag{5}
$$
确实独立取样使样本矩阵和 $M$ 之差的 Hilbert–Schmidt 二阶矩至多 $Z_h^2/m$，另一方面 $\|C\|_{\rm HS}\le C_\psi\sqrt{Z_h}$。这一步允许 $C$ 依赖全部样本。取 $m=\lceil Z_h^2\rceil$，误差随 $h$ 趋零，而在固定 $h$ 送 $\Delta$ 至零时 $m$ 为常数。

## 与左真空协方差的比较

将 $C$ 拆成 $C_0=E_P YY^\mathsf T$ 与 $D_h$ 之和。后者为半正定，算子范数有共同界，且[迹界](coldtrace.md#结论)对 (5) 中任意一列样本成立。因此同一上界可用于样本平均。对 $M$ 的每个方向对角块 $M_{jj}$，按[固定物理格网的谱分解](../guard/folding.md#固定物理网格上的谱)，先送环面和细度后可写为两个半正定矩阵之和，
$$
             \|M_{jj}^{(1)}\|\le C_{K,\lambda,d},
         \qquad\operatorname{tr} M_{jj}^{(2)}
                              \le C(\lambda K)^2 (L/d)^3 .
$$
确实反射回一枚基准胞只涉及坐标置换和正负号，取有限种方向混合仍保持两种上界。第三方向为零。于是用
$$
  \operatorname{tr}(D_h M)
          \le 3\sum_j\operatorname{tr}((D_h)_{jj}M_{jj})
$$
并按先体积、再细度、再 $\Delta\downarrow0$、最后 $h\to\infty$ 的次序，得
$$
             \limsup R^{-3}\mathbb E\operatorname{tr}(D_h M)
                                 \le C_d(\lambda K)^2 .
$$
固定 $h$ 的矩阵维数有限，故谱分解在极限中取即可。

$C_0$ 在前三个极限后是左真空的协方差。每个 $b$ 记 $B(x)=\sum b_{ij} e_j\psi_i(x)$，延零到内盒外。取任意 $\eta>0$，由[真空谱表示](../current/coulomb.md#结论)有充分小的 $p_0>0$，使
$$
       E_{t-}Y(B)^2
         \le (w_{t-}+\eta)\|B\|_2^2+
                   \int_{|p|\ge p_0}|\widehat B(p)|^2
                                                \frac{d^3p}{(2\pi)^3}.
$$
在反射表极限中 $\int\|B\|_2^2\,d\beta/R^3\le1$。高频项按[真空项的平移估计](../guard/equality.md#真空项)在归一平均后至多留下 $2\delta^2$。即把各 $\psi_i$ 换为整胞指标只付 $2\delta^2$，所得表与每个固定物理平移的均方差，按 $h\to\infty,\ \lambda\downarrow0,\ K\to\infty$ 的次序趋零。因为内区胞中心的两个同方向系数之差有该性质，越过内盒壁的部分所占比例趋零。高频能量由这些平移差平方对固定方差高斯的积分控制。大胞反射不改变二阶范数或径向高频能量。

合并上述估计，按所写各极限次序，最后送 $\eta,\delta$ 至零，即得 (2)。

## 截面及密度

记 $D_-(\Delta)=P(t-\Delta)-P(t)+\Delta r_-\ge0$。由[固定热密度的全局支撑式](dualheat.md#精确小源系数与起压区)，对于所有 $a>0$ 有
$$
      G(t-\Delta,a n)\ge
                       \tfrac12\lambda_t(r_-) a^2-D_-(\Delta).
$$
取 $D_-(\Delta)=o(a^2)$ 且 $a^2=o(\Delta)$，用 (2) 得 $\lambda_t(r_-)\le\sigma_-$。反向由[左端支撑式](joint.md#联合支撑式)已有。故得 (1) 及两尺度间的等号。由[整份热场的截面表示](thermalface.md#共同极限的热场表示)，在左真空的整份热场经验律固定时，条件磁压力的小源系数也恰好是 $\sigma_-$。

对密度代价，若 $b>0,\ b^2=o(\Delta)$，有
$$
              \liminf_{\Delta\downarrow0}
                        \frac{2A(t-\Delta,b n)}{b^2}
                                       \ge \frac1{\sigma_-} .
$$
零分母取无穷。在共轭中试任意固定正倍数的 $b n$，再用 (2) 即可。若也有 $D_-(\Delta)=o(b^2)$，则极限取等，因 $\sigma_->0$ 时由磁压力下界直接得 $A(t-\Delta,b n)\le b^2/(2\sigma_-)+D_-(\Delta)$。

本页在 $a^2$ 比 $\Delta$ 小的区域给出上界，没有断言 $\lim_{s\uparrow t}\sigma(s)=\sigma_-$。也未断言热折点两端之间的函数 $\lambda_t$ 一定线性。
