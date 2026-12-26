# 原格上两种磁点次序的平方差

**条件定理，研究推导待复核。** 在[四点正积分](regge.md)同一条零场自由 XY 磁场列上，假设无接触幂二点、$1<q=2\Delta<2$ 以及分离四点共形。以下以原格真实转移和两枚磁点直接读取 $B$。用到[真整层的复隙估计](heat.md)，无需格点二点在比所选尺度更大的半径有额外可和的相对幂。各次极限顺序固定。

## 真转移的两个向量

取物理半径 $R$，$H_R=-R\log A$，$A$ 为时间零整面的一步转移。每枚原格磁点以给定列的点单位归一，即
$$
                 X_R^i(y)=s^i_{(0,[R y])}/b_R .
$$
分量极限二点的系数为一，故 $b_R\asymp a_R$，后者为[盒和单位](heat.md#结论)。$y$ 是二维空间位置，最近格点取整即可。取 $T>X>0$ 及 $x_\pm=\pm X e_1/2$，记
$$
              Q_+=X_R^i(x_+),\qquad Q_-=X_R^j(x_-).
$$
对 $\sigma=\pm1$，$0<\gamma<\epsilon$，设
$$
   v_{\sigma,R}^{ij}=
       e^{-(\epsilon-\gamma/2-\mathrm i\sigma T/2)H_R}
         Q_\sigma\,e^{-(\gamma+\mathrm i\sigma T)H_R}
         Q_{-\sigma}\Omega .
$$
这是在两磁点间加 $\gamma$ 热隙、给共同末端留 $\epsilon-\gamma/2$ 热隙的两个实时间次序，实时间分别为 $T/2,-T/2$。定义
$$
      D_R(\epsilon,T,X,\gamma)
           =\frac{(2\epsilon)^{2q}}8
                      \sum_{i,j=1}^2
                            \|v_{+,R}^{ij}-v_{-,R}^{ij}\|^2 .       \tag{1}
$$
不必在格点先把两个热隙去掉。

给定 $0<\rho,t<1$，置 $r=\rho^2 t,\ w=t$。选几何使
$$
             T+X=\epsilon\frac{1-r}{\sqrt r},\qquad
             T-X=\epsilon\frac{1-w}{\sqrt w} .                    \tag{2}
$$
可取 $T+X=1$，即 $\epsilon=\rho\sqrt t/(1-\rho^2 t)$。则
$$
       \boxed{\quad
          \lim_{\gamma\downarrow0}\lim_R D_R(\epsilon,T,X,\gamma)
                              =\mathcal D(\rho,t).
             \quad}                                                \tag{3}
$$
其中 $\mathcal D$ 是[径向正测度公式 (3)](contour.md#在交叉通道计正权)。特别
$$
       B=\frac9{256}\lim_{\rho\downarrow0}\frac1\rho
           \int_0^{1/2}(1-t^2)\lim_{\gamma\downarrow0}\lim_R
                     D_R(\epsilon,T,X,\gamma)\,dt .                \tag{4}
$$
以 $\beta_\chi$ 原格证明右侧严格正，就由[四点升级](../mirror/scalar.md)得到全磁阶共形。这里仅取得 (3)–(4) 的恒等式。

## 两个次序怎样给出交叉通道相位

配对 $v_{\sigma',R}^{ij}$ 与 $v_{\sigma,R}^{ij}$，内积第二槽线性。先固定 $\epsilon,\gamma>0$；第一槽还允许使用另一 $0<\gamma'<\epsilon$。由[复时间上界和收敛](heat.md)可先送 $R$，得到三段严格正实部时间隙的四点。沿实变量 $T$ 从零到所给点作解析延拓，期间正热隙不变。

把四个位置依次按第一槽的 $+$、第二槽的 $+$、第二槽的 $-$、第一槽的 $-$ 编号。这个**标签**次序固定，不是算子在真空期望中的先后次序。空间位置依次为 $x_+,x_+,x_-,x_-$，欧氏复时间为
$$
     -\epsilon+\sigma'\gamma'/2+\mathrm iT/2,\quad
      \epsilon-\sigma\gamma/2+\mathrm iT/2,\quad
      \epsilon+\sigma\gamma/2-\mathrm iT/2,\quad
     -\epsilon-\sigma'\gamma'/2-\mathrm iT/2 .
$$
在欧氏时间加减 $\mathrm i$ 倍第一空间坐标这两个平面变量中，记 $\lambda=T+X$ 或 $T-X$，
$$
        c_+=(\sigma'\gamma'+\sigma\gamma)/2,\qquad
        c_-=(\sigma'\gamma'-\sigma\gamma)/2 .
$$
代入[交比](contour.md#两个正通道)给
$$
   z_\lambda=\frac{4\epsilon^2-c_+^2}
                   {4\epsilon^2-(c_-+\mathrm i\lambda)^2},
 \qquad
  1-z_\lambda=\frac{(\sigma\gamma-\mathrm i\lambda)
                       (\sigma'\gamma'+\mathrm i\lambda)}
                      {4\epsilon^2-(c_-+\mathrm i\lambda)^2}.       \tag{5}
$$
两对同标号的距离权之积为 $(4\epsilon^2-c_+^2)^q$，和 $T$ 无关。$T=0$ 时这是通常的欧氏单态四点。沿整个路径，$z_\lambda$ 具有正实部，$1-z_\lambda$ 不为零。因而可以始终用交叉道的径向级数，两个新径向变量都是
$$
             \frac{1-\sqrt{z_\lambda}}{1+\sqrt{z_\lambda}}
                        =\frac{1-z_\lambda}{(1+\sqrt{z_\lambda})^2},
$$
其模严格小于一。各幂从 $T=0$ 时的共轭对数连续选支。故所写表达确为格点极限四点的延拓，无需对一个固定格距假设空间转动不变。

当 $\gamma,\gamma'\downarrow0$，第一种 $\lambda$ 始终严格正，各个因子沿途的辐角变化趋于零。第二种从 $-X$ 走到严格正值，(5) 右端分子的两因子辐角变化分别趋于 $-\sigma\pi,\sigma'\pi$，分母的辐角变化趋零。所以在终点，$z_{T+X},z_{T-X}$ 分别趋于 $4r/(1+r)^2,4w/(1+w)^2$，仅有 $1-z_{T-X}$ 的对数多出 $\mathrm i\pi(\sigma'-\sigma)$。新径向变量的对数有同样改变量。

遂有
$$
 \begin{split}
  &\lim_{\gamma,\gamma'\downarrow0}\lim_R
        \frac{(2\epsilon)^{2q}}4
                       \sum_{i,j}\langle v_{\sigma',R}^{ij},v_{\sigma,R}^{ij}\rangle\\
  &\qquad =
     \left(\frac{16rw}{(1-r)^2(1-w)^2}\right)^\Delta
          \int h(r)^a h(w)^b
                     e^{\mathrm i\pi(\sigma'-\sigma)(b-\Delta)}\,d\nu .
 \end{split}                                                       \tag{6}
$$
取极限时终点的两个新径向变量都严格在开盘内，可由正级数支配。同序两项相同，异序取实部，由 (1) 的系数恰得 (3)。特别，$\gamma,\gamma'$ 独立给出同序的 Cauchy 性，故在磁极限 Hilbert 空间也可把 (3) 读成末端热化后的交换子向量平方，两个点本身仍不当作无界算子的普通乘积。

## 只在一个量级测量

式 (4) 由[正测度极限 (1)](regge.md#四点正积分的端点极限)得到。每个固定 $\rho$，在 $0<t<1/2$ 的积分可以先限于紧子区间，依 (5)–(6) 两次极限在紧子区间上一致。最后再去掉紧截断，因 $0\le\mathcal D(\rho,t)\le 2\mathbf G(\rho^2t,t)\le C$。

给定 $0<a<b<\infty$，在 $a\rho\le t\le b\rho$，取 (2) 的 $T+X=1$。此时 $T-X\sim\rho$，$\epsilon\asymp\rho^{3/2}$。只要在该区间有
$$
           \limsup_{\rho\downarrow0}\frac1\rho
              \int_{a\rho}^{b\rho}\lim_{\gamma\downarrow0}\lim_R
                              D_R(\epsilon,T,X,\gamma)\,dt>0 ,
$$
便得 $B>0$。实际上只须测**一个点** $t=\rho$，即
$$
    \boxed{\qquad
        \limsup_{\rho\downarrow0}\lim_{\gamma\downarrow0}\lim_R
             D_R(\epsilon,T,X,\gamma)>0 ,
        \qquad \epsilon=\frac{\rho^{3/2}}{1-\rho^3},\quad
        T+X=1,\quad T-X=\frac{\rho}{1+\rho+\rho^2}.
        \qquad}                                                    \tag{7}
$$
确实 (3) 中的正积分去掉前因子后随 $t$ 递减，而 $\rho/2\le t\le\rho$ 时前因子与端点值一致可比。反过来，若前述任何固定区间有正上极限，则 (7) 也成立。先选 $t\asymp\rho$ 使 $\mathcal D(\rho,t)$ 有正下界，再令 $\rho'=\min(t,(\rho^2t)^{1/3})$。两个自变量 $\rho'^3,\rho'$ 分别不超过原值 $\rho^2t,t$，也都与之可比，所以 $\mathcal D(\rho',\rho')$ 同样有正下界。

$B=0$ 使 (7) 左端趋零。下界中不能只用真空分量。真空分量在 (6) 对应 $\nu$ 的 $d=0$ 部分，给 $\mathcal D$ 的贡献为 $O((\rho t)^q)$，在这里的量级会消失。
