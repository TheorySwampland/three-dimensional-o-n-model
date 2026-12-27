# 光面二次矩小谱带中的有界算子

**研究推导，待复核。** 在[零向旋转轨道](orbit.md)的三维自由 XY、W 下，记
$$
        p=P_v,\quad Q_0=P_{y^2},\quad
        B=P_y^{\rm cut}=\int y\,d\mu(y),\quad
             U(N_s)=e^{2is B}.
$$
这里 $B$ 是光面读数，不代表角向一次项。$p,Q_0,B$ 强交换，$B^2\le pQ_0$，见[光面二阶矩](../action/moment.md)。这次用固定有界局部算子，不要求它是磁场插入。

## 结论

取 $\mathcal O$ 的闭包紧含 $u>0$，$X\in M(\mathcal O)$，$g$ 是 Schwartz 函数，$\widehat g$ 支撑避开 $[-\delta,\delta]$，$\delta>0$。置
$$
     A=\int g(v)\, e^{ivp} X e^{-ivp}dv,\qquad
              A_s=U(N_s) A U(N_s)^* .
$$
积分可按弱算子读取。对 $E>0$，任意可积且平方可积的复系数 $a$ 有
$$
       \boxed{\qquad
       \left\|\int a(s)A_s\,ds\ \mathbf1_{p\le E}\right\|
                    \le C_{\mathcal O,g}\sqrt{1+E/\delta}\,
                                  \|X\|\|a\|_2 .
                \qquad}                                            \tag{1}
$$
整格上的和也有同样上界。特别，对任意 $b\in\mathbb R,\ l>0$，
$P=\mathbf1_{p\le E}\mathbf1_{|B-b|\le l}$，
$$
           \boxed{\qquad
              \|P A P\|\le
               C_{\mathcal O,g}\sqrt{1+E/\delta}\sqrt l\,\|X\|.
                 \qquad}                                           \tag{2}
$$
故 $P=\mathbf1_{p\le E}\mathbf1_{Q_0\le\epsilon^2}$ 可取 $l=\sqrt E\epsilon$。没有对 $p$ 转移在零附近的分量声称同样结论。只得 $\epsilon^{1/2}$，还没有来自质量重数的附加小量。

## 远端交换子的可积界

将 $g$ 以两个频率半轴拆开。先取 $A$ 只使 $p$ 降低至少 $\delta$ 的一半轴，设 $A_s$ 由这一项定义。由谱演算，对 $E\ge0$，
$$
                   A_s \mathbf1_{p\le E}
                 =\mathbf1_{p\le E-\delta} A_s\mathbf1_{p\le E}.
$$
因为 $N_s$ 保持 $p$，转移截断由平移卷积即可。

若 $\mathcal O$ 的两点分别平移 $v,w$ 于 $v$ 方向，再对第二点作 $N_h$，所得相隔平方在 $|h|$ 大时由
$$
            -c_{\mathcal O}h^2+C_{\mathcal O}(|h|+1+|v-w|)
$$
上盖。确实二次项为 $-u_1u_2 h^2$，系数有严格负上界。因此 $|v|,|w|\le c'_{\mathcal O}h^2$ 且 $|h|$ 充分大时，两个局部算子对易。由于两个半轴上的时间核均快速衰减，对每个 $N>0$ 有
$$
             \|[A_s,A_t^*]\|\le
                          C_N\|X\|^2(1+|s-t|)^{-N}.
$$
故 $Z=\int a(s)A_s ds$ 满足
$\|[Z,Z^*]\|\le C\|X\|^2\|a\|_2^2$，只用可积卷积核。

## 在有限动量带上截断下降次数

令 $q(E)=\|Z\mathbf1_{p\le E}\|^2$，负 $E$ 时取零。由单向转移，
$$
       q(E)\le\|Z^*\mathbf1_{p\le E-\delta}\|^2
                     \le q(E-\delta)+\|[Z,Z^*]\| .
$$
迭代至负值，$q(E)\le(1+E/\delta)\|[Z,Z^*]\|$，再用一次交换子比较给伴随同阶上界。另一半轴取伴随后使用。相同论证对离散和成立，得到 (1)。

最后取 Schwartz 核 $a_0$，使 $\int a_0(s)e^{isx}ds$ 在 $[-4,4]$ 上为一。以 $a(s)=l a_0(ls)$ 平均，得
$$
                     PAP=P\left(\int a(s)A_s ds\right)P,
$$
因两端的 $2B$ 谱值之差至多 $4l$。而 $\|a\|_2=\sqrt l\|a_0\|_2$，(1) 即给 (2)。
