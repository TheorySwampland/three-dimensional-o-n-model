# 一枚远磁腿与未来锥模谱的对数尾

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的精确标度协变磁极限，实分量二点 $|x-y|^{-2\Delta}$，$1/2<\Delta<1$，无接触质量。使用两个输入。

* [欧氏单腿展开 (5)](../surface/orbit.md#给出所有阶的外腿展开)及其系数界。可由[半次预测中单磁腿的双向取等](../surface/schur.md#两个单腿对角项)取得。
* [未来锥的一次空间](../modular/cone.md#只剩一个概率测度)上，模生成元减去伸缩生成元的压缩概率谱 $\nu$ 满足
$$
      \boxed{\qquad
      \int_1^\infty \log\frac1{\nu([R,\infty])}\,
                          \frac{dR}{R^2}=\infty .
      \qquad}                                                       \tag{1}
$$
区间包含可能的附加谱点 $\infty$，分母为零时对数取正无穷。任意小的正指数矩足够，$\nu([R,\infty])\le C\exp[-cR/\log(2+R)]$ 也足够。

则全部磁矩及场律共形协变。两个输入均未从格点本身推出。尤其单有 $\nu$ 的有限多项式矩并不给 (1)。以下用单根的[共同复管域](tube.md)处理每一个固定实时间词。每词所需的时间平移可任意大，不要求同一次平移覆盖全部阶数。

## 每个词经过一次晚移就够

沿用[未来锥记号](../modular/cone.md#未来锥的一次空间)。在实时间令 $V$ 为开未来锥，$E$ 为 $V$ 中有限自伴磁多项式作用真空的实闭包。$E_1$ 为第一分量在 $V$ 内实一次词的实闭包，$\mathcal H_1$ 为该分量在全时空的一次复空间，$\Pi_1$ 为复正交投影。记 $T(a)$ 为实时间平移，$a>0$。先断言对每个紧支于 $V$ 内的有限自伴词 $P$，令 $v=\Pi_1P\Omega$，则
$$
                       T(a)v\in E_1                                   \tag{2}
$$
对所有充分大 $a$ 成立。

事实上 $E_1$ 的辛补由 $e^{i\pi\Delta}\phi^1(-x)\Omega$ 的实未来锥涂抹生成。对任意 $x\in V$，把根放在 $-x$，其余腿置于原支撑晚移 $a$ 之后。由[共管等式 (4)](tube.md#共同复管域)的过去版本，根在最左侧的真空值等于根在最右侧的真空值乘 $e^{2\pi i\Delta}$。过去版本对时间坐标反号再取复共轭即可，由欧氏时间反射对称成立。若其它腿数不超过 $n$，原支撑在半径 $R$ 的双锥内，则 $a>(2n+1)R$ 对全部 $x\in V$ 都够。确实反号后的 (3) 中仍可取 $v_i=(2iR,0)$，而来自 $-x$ 的共同未来向量可直接加到每个 $w_i$。在每个乘积上保留其原次序，再用 $P=P^*$，便得与上述辛补的配对为实数。这给 (2)。不需要假设整个未来锥的真空分离性。

## 物理伸缩负频受模谱正尾控制

写 $e^{isD}$ 为实际伸缩，$\mathcal R=E\cap iE$。在 $\mathcal R^\perp$ 上以 $K$ 表示标准实空间部分的模生成元，规范为 $\delta=e^{-2\pi K}$。令 $W=K-D$，在 $\mathcal R$ 上以符号 $\infty$ 补充。按[模谱压缩](../modular/cone.md#可有复退化部)，$K,D$ 强对易，$W$ 的每枚谱投影压到 $\mathcal H_1$ 为 $\nu$ 的相应质量乘恒等。$\Pi_1$ 与 $D$ 的谱投影对易。

由 (1)，$\mathcal H_1\perp\mathcal R$。对 $w\in E$，其标准部分 $w_0$ 满足 $\|e^{-\pi K}w_0\|=\|w_0\|$。分解 $D<-R$ 中的 $W\le R/2$ 与 $W>R/2$ 两段，前者有 $K<-R/2$，后者用 $\|\Pi_1\mathbf1_{W>R/2}\|^2=\nu((R/2,\infty])$，得到
$$
       \|\mathbf1_{D<-R}\Pi_1 w\|\le
          (e^{-\pi R/2}+\sqrt{\nu([R/2,\infty])})\|w\|.             \tag{3}
$$

## 一次空间的直线 Fourier 变换

按[一次谱表示](../modular/cone.md#只剩一个概率测度)，动量写成 $p=\rho u$，$\rho>0$，$u$ 在单位上叶双曲面，测度为常数乘 $\rho^{2\Delta-1}d\rho\,du$。对 $v\in\mathcal H_1$ 写
$$
   F(t,u)=e^{\Delta t}v(e^t u),\qquad
   G(\rho,u)=\rho^{-1/2}F(\log\rho,u)\quad(\rho>0).
$$
$F$ 为 $L^2(dt\,du)$ 元，$G$ 为直线正侧的 $L^2(d\rho\,du)$ 元。按下式补到负侧，
$$
        G(-\rho,u)=e^{i\pi(\Delta-1/2)}\overline{G(\rho,u)}
                       \qquad(\rho>0).
$$
实时间晚移 $T(a)$ 在整个直线上给 $G$ 乘 $e^{ia\rho u_0}$。所有一维 Fourier 变换用核 $e^{-ist}$、酉归一。伸缩在 $F$ 上为 $F(t+s,u)$，所以 $D$ 在 $\widehat F$ 上为乘以频率。断言
$$
   v\in E_1\quad\Longleftrightarrow\quad
                \widehat G(\lambda,u)=0\quad(\lambda<0).             \tag{4}
$$

为见此，置 $H(y,u)=e^{y/2}\widehat G(-e^y,u)$。直接取 Mellin 变换，省略 $u$，得
$$
 \widehat H(s)=\frac{\Gamma(1/2-is)}{\sqrt{2\pi}}
    \left[e^{i\pi/4+\pi s/2}\widehat F(-s)
         +e^{i\pi(\Delta-1/2)}e^{-i\pi/4-\pi s/2}
                        \overline{\widehat F(s)}\right].             \tag{5}
$$
确实，先在 $\rho>0$ 取光滑紧支函数，在 $v=e^y$ 的积分中加 $e^{-\epsilon v}$。内层积分为 $\Gamma(1/2-is)(\epsilon-i\rho)^{-1/2+is}$，两半轴的极限给出所示相位。左边在 $L^2$ 收敛，右边先在频率紧集识别。因 $|\Gamma(1/2-is)|^2=\pi/\cosh(\pi s)$，两个乘子均有界，故由稠密性得一般公式。

(5) 为零等价于
$$
            \widehat F(-s)=e^{i\pi\Delta-\pi s}
                                      \overline{\widehat F(s)} .
$$
这正是一次 Tomita 实条件 $e^{-\pi D}v=J_1v$，其中 $J_1$ 在动量表示是 $e^{i\pi\Delta}$ 乘复共轭。等式本身给出所需定义域，故得 (4)。在 (5) 的正频率尾，(3) 还给出
$$
   \|\mathbf1_{s>R}\widehat H\|_2\le
          C\left(e^{-\pi R/2}+\sqrt{\nu([R/2,\infty])}\right)
                                      \|P\Omega\|                    \tag{6}
$$
于 $v=\Pi_1P\Omega$。

## 半线上的对数积分

由 (2)、(4)，$\widehat G(\lambda,u)$ 在 $\lambda<-a u_0$ 时为零。于是 $H(y,u)$ 支在 $y\le\log(a u_0)$。若 $H$ 非零，取双曲面上一块有界区域及一枚支在其中的二次可积向量作配对，可得非零标量函数 $h(y)$，支在某条左半线，且 $\widehat h$ 的正尾也满足 (6)，常数可以改变。

任何这样的非零半线函数必满足
$$
                \int_\mathbb R
                    \frac{\log^- |\widehat h(s)|}{1+s^2}\,ds<\infty .
                                                                         \tag{7}
$$
这里 $\log^- t=\max(0,-\log t)$。平移到支在 $y\le0$ 后，$\widehat h$ 延到上半平面的 Hardy 二阶空间，因高度 $b$ 只乘 $e^{by}$。取一个非零内点为中心映到单位盘。模平方有正调和上盖，可取边值模平方的 Poisson 积分，由 Fourier 支撑及 Jensen 即得。因此圆周对数的正部积分一致有界，Jensen 公式又给出负部积分的一致上界。以径向极限及 Fatou 回到半平面便得 (7)，所取中心的 Poisson 权与 $(1+s^2)^{-1}$ 可比。

然而在 $[j,j+1]$ 上对模平方取对数 Jensen，再用 (6)，
$$
    \int_j^{j+1}\log^-|\widehat h(s)|\,ds
        \ge \tfrac12\min\left(\pi j,\log\frac1{\nu([j/2,\infty])}\right)
                 - C_P .
$$
右侧除以 $1+j^2$ 后的级数发散。确实不截到 $\pi j$ 时由单调性和 (1) 即得；若有无穷多处超过截断值，则从这些 $j$ 取互不交的 $[j,2j]$，每段都贡献固定正常数。矛盾。故 $H=0$，由 (4) 直接得到 $\Pi_1P\Omega\in E_1$，不再带任何晚移。

对所有自伴词取实闭包，得 $\Pi_1 E\subset E_1$。由[未来锥一次实投影的判据](../modular/cone.md#结论)得到全部磁场的共形律。证明不对任意阶实时间词假设欧氏表达，只用逐词的一次有限晚移和全空间共用的谱尾。
