# 旋转任意角型时的压强缺损与指定横向曲率

**有限图推导，待复核。** 取[已有正场](background.md)的有限铁磁 XY 图。固定端 $A$，在端外给两组沿第一轴的非负场 $w,v$，可分别在 $W,B$ 上取硬钉扎。记
$$
    T=T(A,v\mid w),\qquad S=T(A,w+v).
$$
$T$ 只用在已有背景 $w$ 时，$A$ 与**新场** $v$ 的混合角导数。$S$ 则同时转动背景和新场。以下常数 $C_S$ 可取 $\exp\{C(1+S)\}$，不要求 $T$ 与 $S$ 同阶。

以 $\mu_0,\mu_1$ 分别表给 $w$ 和给 $w+v$ 的律，在 $A$ 上的完整真角密度比记为 $h(a)$，$a$ 是任意给定的角型。令 $+$ 表所有端角为零，定义
$$
                      D(a)=\log\frac{h(+)}{h(a)} .
$$
则
$$
    \boxed{\qquad 0\le D(a+\alpha)
                 \le C_S\big(D(a)+T\big)\quad(\alpha\in\mathbb R).
                \qquad}                                              \tag{1}
$$
$\alpha$ 同时加在 $A$ 每个角上。特别地，只要 $a$ 能放在**任一闭半圆**中，就有
$$
                         |\log h(a)|\le C_S T .                       \tag{2}
$$
同样的对数费用适用于任意方向的有号单轴真表、横色内部 FK 开闭、合并及一批共同号。即使原有背景高度偏向一个方向，少量增场的费用仍只乘指定的 $T$。下文对任意角型证明 (1)，对不在半圆的角型，本式还需要一个方向上的缺损。

## 单个增压导数的正定核

先取有限 $w,v$，固定 $\lambda\in[0,1]$，用真实背景 $w+\lambda v$。令 $F(\alpha)$ 为给定 $A$ 角型 $a+\alpha$ 时的配分，$F_+(\alpha)$ 表示所有端角均为 $\alpha$ 时的配分。定义
$$
      m(\alpha)=\partial_\lambda\log F(\alpha)
                     =\sum_{j\notin A}v_j E_{a+\alpha} X_j ,
              \qquad m_+(\alpha)=\partial_\lambda\log F_+(\alpha).
$$
此处 $F_+(d),m_+(d)$ 均为偶函数。对 $\alpha,\beta$ 置 $c=(\alpha+\beta)/2$，$d=(\alpha-\beta)/2$，则实核
$$
       \boxed{\qquad
          K(\alpha,\beta)=F(c) F_+(d)\,[m_+(d)-m(c)]
                                      \quad\text{半正定}.
              \qquad}                                                \tag{3}
$$

事实上将所有边和场写作 $J_e\cos(l_e\cdot\theta+\eta_e(\alpha))$，其中 $\theta$ 是端外变量，$l_e$ 为整数向量，$\eta_e(\alpha)$ 对 $\alpha$ 仿射，斜率与端角型 $a$ 无关。取相位的实提升。对任意多重指标 $n=(n_e)$ 记
$$
  I_{n,j}(\alpha)=
       \int \sin\theta_j\prod_e
             \cos^{n_e}(l_e\cdot\theta+\eta_e(\alpha)/2)\,d\theta .
$$
用[双角配分恒等式 (2)](../../walsh/finite/opposite.md#任意相位)的代换，带上
$2\sin\theta_j\sin\theta'_j
 =\cos(\theta_j-\theta'_j)-\cos(\theta_j+\theta'_j)$，得到
$$
      K(\alpha,\beta)=2\sum_{j\notin A}v_j
             \sum_n\left(\prod_e \frac{(2J_e)^{n_e}}{n_e!}\right)
                                 I_{n,j}(\alpha)I_{n,j}(\beta).
$$
因为两份相位半和是角型 $a+c$ 的相位，半差是全端角 $d$ 的相位。两份新变量仍为独立 Haar，展开绝对收敛。这证明 (3)，也可直接对右侧逐项求固定阶导数。

## 对数的二阶下界

写
$$
      S_\lambda=-\partial_\alpha^2\log F_+(0),\qquad
      L_\lambda=\partial_\lambda S_\lambda=-m_+''(0)\ge0 ,
         \qquad D_\lambda(\alpha)= F(\alpha)[m_+(0)-m(\alpha)] .
$$
非负性可从全对齐比较得到。由 (3)，对角值为
$F_+(0)D_\lambda(\alpha)$，一侧一阶偏导为 $F_+(0)D_\lambda'(\alpha)/2$，混合导数为
$$
 \left.\partial_\alpha\partial_\beta K(\alpha,\beta)\right|_{\beta=\alpha}
      =\frac{F_+(0)}4\left(D_\lambda''(\alpha)
                       +S_\lambda D_\lambda(\alpha)
                       +L_\lambda F(\alpha)\right).
$$
故导数向量与原向量的 Cauchy 不等式给
$$
       (D_\lambda')^2\le
        D_\lambda\big(D_\lambda''+S_\lambda D_\lambda+L_\lambda F\big).
                                                                    \tag{4}
$$
取 $b>L_\lambda\sup F$，由 (4) 对 $D_\lambda>0$ 处有
$$
              \big(\log(D_\lambda+b)\big)''\ge -S_\lambda-1 .
$$
零点处由 $D_\lambda\ge0$ 也成立。从一周期的最大点沿最短弧积分至任意点，导数起值为零，故
$$
      \sup D_\lambda+b
          \le e^{\pi^2(S_\lambda+1)/2}
                                      \,(\inf D_\lambda+b).
$$
令 $b$ 降至 $L_\lambda\sup F$。由[任意角型的整圈振幅 (1)](../locality/orbit.md#任意整数速度)，
$\sup F/\inf F\le e^{\pi^2 S_\lambda}$。又 $S_\lambda\le S$，故对任意 $\alpha,\beta$，
$$
       m_+(0)-m(\alpha)
          \le e^{C(1+S)}
                  \left(m_+(0)-m(\beta)+L_\lambda\right).           \tag{5}
$$
这里使用的是两份**不同**相位的 Gram 核导数，单用每份相位各自的模上界会留下完整背景的费用。

## 只付新场的混合项

有
$$
                     \int_0^1 L_\lambda\,d\lambda
                         =S_1-S_0\le T .                             \tag{6}
$$
先用有限场 $u$ 逼近 $A$ 上的零角钉扎，则差值的相应表达为
$$
          u^{\mathsf T}K_{u+w+v}v+
                  u^{\mathsf T}(K_{u+w+v}-K_{u+w})w .
$$
第二项非正，因横向核随非负纵场[逐项下降](../../lee/response.md)。送 $u$ 至硬钉，得 (6)。于是对 (5) 积分正好得到 (1)。$w,v$ 送至互不交且与 $A$ 互离的硬钉时，读数和指定混合导数的极限如[已有正场](background.md#移动一个端分别看另两组)。

由[正交比较 (2)、(3)](background.md)，
$0\le\log h(+)\le2\log(2)\,T$，在 $X\ge0$ 的闭半圆中 $\log h(a)\ge-2\log(2)\,T$。若任一旋转可使角型落入此半圆，代回 (1) 即得 (2)。

## 一端有号单轴和附加合并

取任意非负私有读出权 $f(a)$，可含附加事件。记
$$
    H_f(\alpha)=
        \frac{\int f(a)\,\mu_1(d(a+\alpha))}
             {\int f(a)\,\mu_0(d(a+\alpha))},
             \qquad d_f(\alpha)=\log\frac{h(+)}{H_f(\alpha)} .
$$
分母非零时，
$$
           0\le d_f(\alpha)
                      \le e^{C(1+S)}(d_f(0)+T) .                    \tag{7}
$$
事实上 $e^{-d_f(\alpha)}$ 是 $e^{-D(a+\alpha)}$ 对概率 $\nu_\alpha$ 的均值，其中 $\nu_\alpha$ 正比于 $f(a)\mu_0(d(a+\alpha))$。整圈振幅界使 $\nu_\alpha\le e^{2\pi^2 S}\nu_0$。由 (1)，
$$
       1-e^{-d_f(\alpha)}
               \le e^{C(1+S)}(1-e^{-d_f(0)}+T).
$$
这里用 $1-e^{-c x}\le c(1-e^{-x})$，$c\ge1,x\ge0$。若 $d_f(\alpha)\le1$ 直接得到 (7)。若大于一，前式给 $d_f(0)+T\ge c_1 e^{-C(1+S)}$，再用两份律的整圈振幅
$d_f(\alpha)\le d_f(0)+2\pi^2 S$ 即可。对逐点资料，亦可先对资料的每个事件应用，再传给密度。

于是对于任意投影轴，给 $A$ 上的全部有号投影、正交轴的内部 FK 开闭及合并，还可指定一批正交色分量取同一符号，所得两律的逐点对数密度比绝对值不超过 $C_ST$。确实先把指定的公号转到 $X+$，此时用[单轴真值 (3)](background.md#任意带号横向真坐标)，于是 $d_f(0)\le4\log(2)\,T$。随后用 (7) 转回。内部开闭和合并都按各自随角型转动的坐标读取。这个论证也允许把许多正端点记录的任意非负混合从一种坐标系转到另一种。
