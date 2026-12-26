# 主模与余模混合时保留正确的临界阶

**研究推导，待复核。** 在[任意层间收缩](blend.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列上工作。此处允许主模与余模之间有交叉项，也允许任意数量的主模特征值趋一。需要一项关于收缩本身的 Schur 补条件。

## 条件和结论

有 $m\ge2$ 个独立原层，$m$ 固定。以 $M$ 表全体主磁读数，维数 $r=m N$，$\pi_i$ 取第 $i$ 层，$X$ 是一切余模式，协方差为 $\mathcal K$。令
$$
         \mathcal B=\begin{pmatrix} C&D^{\mathsf T}\\D&S\end{pmatrix}
$$
为全空间上的任意实对称收缩，每一层的对角块为零。写
$$
         A=I-C,\qquad L=A-D^{\mathsf T}(I-S)^\dagger D,
         \qquad R_0=(\tau I+A)^{-1/2}.
$$
$\dagger$ 是在像空间上取逆，正交补取零。因 $I-\mathcal B\succeq0$，$\operatorname{Ran} D\subset\operatorname{Ran}(I-S)$，且 $L\succeq0$。假定对一个固定 $\delta>0$ 有
$$
                               L+\tau I\succeq\delta(A+\tau I).                    \tag{1}
$$
这容许 $S$ 有特征值一，$C$ 也可取到一。在 $A$ 为 $O(\tau)$ 的方向不必单独保留 $L$ 的正下界。

用当前格距上的量
$$
       T=\mathcal K^{1/2}S\mathcal K^{1/2},\qquad
       A_*=A-D^{\mathsf T}\mathcal K^{1/2}(I-T)^{-1}\mathcal K^{1/2} D .
$$
则有
$$
  \boxed{\begin{aligned}
    &\det(\tau I+A)^{1/2}\,
          \mathbb E e^{Y^{\mathsf T}\mathcal B Y/2}\\
    &\quad=\frac{\det{}_2(I-T)^{-1/2}}{(2\pi)^{r/2}}
       \int_{\mathbb R^r}
          e^{-u^{\mathsf T}R_0 A_* R_0 u/2}
                          \prod_i\mathcal L(\eta\pi_i R_0 u)\,du+o(1).
  \end{aligned}}                                                     \tag{2}
$$
$\mathcal L$ 为单层磁根剖面。右端主项在固定的正紧区间内，误差对满足 (1) 的收缩一致。确实 $A_*\preceq A$ 且按[夹心后的 Schur 补 (3)](blend.md#schur-补)有 $A_*\succeq cA$。另有 $\eta^2 R_0^2+R_0 A R_0=I$，$\mathcal L$ 在全空间有高斯上界且在紧集上有正底。行列式由 $\|T\|<1$ 的统一余量与平方谱尾控制。若 $D=0$，式 (2) 包含[任意主空间及不同趋一宽度](free.md#趋向临界的主特征值)。

## 平移复高斯的收缩

取[联合复高斯](fock.md#一个有限维的复高斯估计) $Z=(Z_i)$，有 $\mathbb E ZZ^{\mathsf T}=S,\ \mathbb E ZZ^*=I$，每层边缘 $\gamma_i$ 为标准圆复高斯。对实向量 $l\in\operatorname{Ran}(I-S)$，有
$$
         \left|\mathbb E_Z\prod_i f_i(Z_i+l_i)\right|
         \le e^{l^{\mathsf T}(I-S)^\dagger l/2}
                            \prod_i\|f_i\|_{L^2(\gamma_i)} .          \tag{3}
$$
先取 $f_i$ 为有界实信号的全纯指数向量 $e^{z^{\mathsf T}x}$ 的有限测度积分，测度可有号。
令 $a=(I-S)^\dagger l$，
$$
               g_i(z)=e^{-a_i^{\mathsf T}z-|a_i|^2/2} f_i(z+a_i).
$$
在圆复高斯上平移实部，可知 $\|g_i\|_2=\|f_i\|_2$。逐个实指数向量计算给
$$
       \mathbb E_Z\prod_i g_i(Z_i)
         =e^{-a^{\mathsf T}(I-S)a/2}\mathbb E_Z\prod_i f_i(Z_i+l_i).
$$
直接用[复高斯收缩 (2)](fock.md#一个有限维的复高斯估计)即得 (3)。指数中的 $1/2$ 利用全纯平移，若直接在实密度上平移再取模，会损失这一因子。下文 $f_i$ 还可取同协方差的高斯信号报告。先将信号限在大球内，未平移的全纯函数按二次均值收敛，由两份信号内积的指数可积。平移后的多线性泛函由 (3) 连续延拓。只用正测度的各项也可先按实信号作积分，再用单调收敛。

## 在主磁参数上作固定宽度的平滑

令
$$
      U(y,X)=-\tfrac12 y^{\mathsf T} A y+
                     \langle Dy,X\rangle+\tfrac12 X^{\mathsf T} S X ,
\qquad
      Z_\epsilon=\mathbb E_{Y,G}
                      e^{|M|^2/2+U(M+\epsilon G,X)}
$$
其中 $G$ 是独立标准 $r$ 维高斯，$0<\epsilon\le1$。$Z_0$ 就是待求配分。每层构造
$$
       f_i(y_i,z)=(2\pi\epsilon^2)^{-N/2}
             \mathbb E e^{|M_i|^2/2-|M_i-y_i|^2/(2\epsilon^2)+
                                                    z^{\mathsf T}X_i}.
$$
对每个固定 $\epsilon$，在 $L^2(d\gamma_i)$ 中有
$$
 \begin{aligned}
    f_i(y_i,z)
       &=(2\pi)^{-N/2}\mathcal L(\eta y_i)
                     e^{z^{\mathsf T}\mathcal K_{ii} z/2}+o(1),\\
    \|f_i(y_i,\cdot)\|_2&\lesssim_\epsilon e^{-c|\eta y_i|^2}.
 \end{aligned}                                                       \tag{4}
$$
误差对 $y_i$ 一致。事实上取[逐点余报告 (5)](pinpoint.md#位置余量的完整报告)中 $\beta=\epsilon^{-2}-1$，用[指数向量等距](fock.md#单层的全纯平方范数)即可。有限图的同协方差高斯可代替极限余报告，因平方谱尾一致。第二行用[高斯包络 (1)](free.md#一致的高斯包络)。

把 $M+\epsilon G$ 的实际值记为 $y$，得
$$
       Z_\epsilon=\int e^{-y^{\mathsf T} A y/2}
             \mathbb E_Z\prod_i f_i(y_i,Z_i+(Dy)_i)\,dy .
$$
令 $y=R_0 u$，与 (2) 同样归一，体积因子恰好消去。由 (3)–(4) 得关于 $u$ 的可积上界
$$
            C_\epsilon e^{-y^{\mathsf T} L y/2-c\tau|y|^2}
                         \le C_\epsilon e^{-c' |u|^2},
$$
最后一步用 (1)。在每个紧集，按 (3) 可将各层依次换为 (4) 中的高斯项，因为 $y^{\mathsf T}(A-L)y\le |u|^2$。替换后也有同一可积上界。对高斯余信号作带源 $Dy$ 的二次积分，一次迹为零，得到 (2) 的右边主项。因此每个固定 $\epsilon$ 时，(2) 对 $Z_\epsilon$ 成立，尤其对 $\epsilon=1$ 有一致上界。

## 去掉平滑

先对 $G$ 积分，令 $b=A M-D^{\mathsf T}X$，得到
$$
      \det(I+\epsilon^2 A)^{1/2} Z_\epsilon
        =\mathbb E e^{Y^{\mathsf T}\mathcal B Y/2}
            \exp\{\tfrac{\epsilon^2}2
                         b^{\mathsf T}(I+\epsilon^2 A)^{-1}b\}.
$$
右侧两因子均在同一份期望中。因 $0\preceq A\preceq2I$，最后的指数至多是取 $\epsilon=1$ 时指数的 $3\epsilon^2$ 倍。若 $3\epsilon^2\le1$，用凸性得
$$
      0\le \det(I+\epsilon^2 A)^{1/2} Z_\epsilon-Z_0
                         \le3\epsilon^2\det(I+A)^{1/2}Z_1 .
$$
式中 $Z_1$ 是平滑宽度一的量。归一以后先取格距极限，最后让 $\epsilon\downarrow0$，即证 (2)。

若 $L$ 比 $A$ 退化得更快，(3) 的平移费用可能用尽 $A$，上面的主积分界便不够。主空间本身有固定正端谱隙时另有[无需 (1) 的大偏差证明](strict.md)。本页没有排除主空间临界且同时存在额外混合退化方向的情况。
