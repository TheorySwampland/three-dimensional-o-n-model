# 窄带相位的带噪线性观测需要多少信息

**研究推导，待复核。** 在[线性磁源下的指数抵消 (3)](twistline.md#条件读数与有限表)中，取模一的局部相位 $u_\eta$，$z$ 为一个避开指定小盘族的开集中的全部磁角记录，允许含整个宽 $b\eta$ 的边带。取固定非平凡作用 $\chi(V)\ne1$。有限张窗的实线性磁迹记作 $S=(A(f_i))_{i=1}^n$，令
$$
                      Y=S+G,\qquad G\sim N(0,I_n)
$$
且 $G$ 独立于真记录。于是有与 $n$ 和各窗都无关的 $a,c,C>0$，使
$$
 \boxed{\quad
 E\,|E[u_\eta\mid Y,z]|
      \le C e^{-c/\eta}
          +\Pr\left\{\min_{j\le M}\|S-b_j(z)\|^2>a/\eta\right\},
              \qquad M\le e^{a/\eta}.
       \quad}                                                       \tag{1}
$$
其中 $b_j(z)$ 是任意可测的候选信号，范数是欧氏范数，$M\ge1$。只需 $\eta$ 充分小。还可在 $z$ 中加入与全部场和噪声独立的随机数。窗表本身预先固定。

特别设 $\Sigma=E[SS^\top]$。有同样与维数无关的常数使
$$
       \boxed{\quad
       E\,|E[u_\eta\mid Y,z]|
            \le C e^{-c/\eta}+C\eta\,\log\det(I+\Sigma).
              \quad}                                                \tag{2}
$$
因此若 $\log\det(I+\Sigma)=o(\eta^{-1})$，则任何只读 $(Y,z)$、模至多一的估计与相位均渐近不相关。下面给出不使用密度光滑界的证明。

## 一枚候选点附近的读数

记 $N=1/\eta$。上游结论是
$$
      \sup_{\theta\in\mathbb R^n}
                E_z\, |E[u_\eta e^{i\theta\cdot S}\mid z]|
                                      \le C_0 e^{-c_0 N}.           \tag{3}
$$
先取一枚 $b(z)$，写 $D=S-b(z)$ 和 $X=\|D\|^2/2$。取整数 $K\ge1$，令
$$
 \begin{aligned}
     R_K(X)&=\sum_{j=0}^{K}{K+j-1\choose j}
                                  (1-e^{-X/K})^j,\\
     h_K(X)&=e^{-X} R_K(X).
 \end{aligned}
$$
显然 $0\le h_K\le1$，因为把和式延到无穷给一。若 $X\le K/8$，则 $1-e^{-X/K}\le1/8$，由二项式系数上界 $2^{K+j}$ 求和得 $1-h_K\le C e^{-c K}$。


对每个 $z$，将权 $u_\eta h_K(X)$ 下 $Y-b(z)$ 的复测度写成相对标准高斯 $\gamma_n$ 的密度
$$
             L_z(y)=E[u_\eta h_K(X)e^{y\cdot D-X}\mid z].
$$
有精确等式
$$
  \int |L_z(y)|^2\,d\gamma_n(y)
      =\int |E[u_\eta R_K(X)e^{i\theta\cdot D}\mid z]|^2
                                             \,d\gamma_n(\theta).   \tag{4}
$$
确实给定 $z$ 取两份独立样本，第二份记撇。左边展开后高斯积分给 $h_K(X)h_K(X') e^{D\cdot D'}$，正是 $R_K(X)R_K(X') e^{-\|D-D'\|^2/2}$，为右边积分给出的核。可先取绝对值估计换序，因 $R_K$ 有界。

将 $R_K(X)$ 展为 $e^{-lX/K}$ 的有限和，系数绝对值和至多 $C_1^K$。每份 $e^{-lX/K}$ 都是独立中心高斯频率 $T$ 的 $e^{iT\cdot D}$ 平均。因此用 (3)，$D$ 中的 $b(z)$ 只产生条件相位，得
$$
    E_z |E[u_\eta R_K(X)e^{i\theta\cdot D}\mid z]|
                           \le C_1^K C_0 e^{-c_0 N}.
$$
绝对值本身至多 $C_1^K$。代入 (4) 再作 Cauchy，任意 $|F|\le1$ 均满足
$$
       |E[u_\eta h_K(X) F(Y,z)]|
                               \le C_1^K\sqrt{C_0}e^{-c_0N/2}.       \tag{5}
$$
取 $K=\lfloor\epsilon N\rfloor$，$\epsilon>0$ 足够小，使右端不超过 $C e^{-c_0N/4}$。保留 $h_K$ 是为了只用已知的实频率估计，整个证明没有把高维高斯密度的最大值乘以一个大球体积。


## 由带噪报告选择候选点

令 $I$ 是与 $Y$ 最近的 $b_j(z)$ 的编号，同距取最小编号。在 $\min_j\|S-b_j\|^2\le aN$ 上，选真信号最近的编号 $j_0$。取 $a$ 足够小使 $\sqrt{aN}\le\sqrt K/8$。给定 $S,z$，若 $\|S-b_j\|=r>\sqrt K/2$ 的编号被选中，必有
$$
               2 G\cdot (b_j-b_{j_0})\ge r^2-aN .
$$
因为 $\|b_j-b_{j_0}\|\le r+\sqrt{aN}\le5r/4$，相应的一维高斯概率至多 $e^{-c_2 K}$。故
$$
       E[1-h_K(\|S-b_I\|^2/2)]
                 \le\Pr\{\min_j \|S-b_j\|^2>aN\}
                              + C e^{-cK}+M e^{-c_2 K}.
$$
对 $E[u_\eta F(Y,z)]$ 加入此权后，逐 $j$ 用 (5)，把 $\mathbf1_{\{I=j\}}$ 并入 $F$，误差至多 $C M e^{-c_0N/4}$。继续减小 $a$ 使两处 $M\le e^{aN}$ 都可吸收。对 $F$ 取上确界即为 (1)。

## 协方差行列式

写 $D_*=\log\det(I+\Sigma)$。只须考虑 $D_*\le c_* N$，否则增大 (2) 中常数即可。将信号作正交变换，按 $\Sigma$ 的特征值 $\lambda_j$ 分成大于一与至多一两组。大值组维数 $m\le D_*/\log2$。小值组的 $E\|S_{\rm 小}\|^2\le2D_*$。由 Markov，除去概率 $C_a D_*/N$ 的事件，同时有
$$
          \|S_{\rm 小}\|^2\le aN/2,\qquad
          \sum_{\lambda_j>1} S_j^2/\lambda_j\le aN/2 .
$$


在后一个椭球中取极大 $\sqrt{aN/2}$ 分离网。以各网点为心的半间距球互离，均在该椭球的 $3/2$ 倍中，因原椭球含同心半径 $\sqrt{aN/2}$ 的球。体积比较得网点数至多 $3^m\prod_{\lambda_j>1}\sqrt{\lambda_j}\le e^{C D_*}$。大值组空时取一个点。把各网点在小值组补零，得所需的 $aN$ 平方误差网。取 $c_*$ 充分小即可用 (1)，得 (2)。若有可数张窗且协方差为迹类，逐有限表用 (2) 后取条件期望极限即可。

相位的精确开片实现允许用任意多线性测量作逼近，见[局部生成](../clock/atomic.md#结论)。本页未能以 $o(1/\eta)$ 的代价做到这一点。
