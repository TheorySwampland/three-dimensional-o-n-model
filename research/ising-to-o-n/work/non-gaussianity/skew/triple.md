# 单横轴的混合四阶常数三

**研究推导，待复核。** [锥内的混合累积量](mixed.md)所给四阶常数可以缩小到三，足以把[确定剂量的终时问题](terminal.md)换成一份后验细化条件。也可不用原来的报告，从一组横轴上直接找有信息的报告。下文给出精确的阈值和允许的误差，尚未实现所需的细化或信息量。

## 两枚磁读数

固定任意非负磁窗 $f$，写 $X,Y$ 为同窗的两根实轴，均不乘 $\sqrt2$。假设实概率律 $\pi$ 的
$$
                 Z(x,y)=\pi\exp(-\mathrm i x X+y Y)
$$
有实多项式紧一致逼近，每个逼近在 $\operatorname{Im}x>|\operatorname{Im}y|$ 时无零点。此条件由[实锥](../../continuity/cone-source.md#实铁磁图)特化得到，$Y$ 上允许已有场。令
$$
   u=\pi X^2,\quad m=\pi Y,\quad
   c=\operatorname{Cov}_\pi(X^2,Y),\quad
                    D_\pi=u^2-\pi[X^4]/3.
$$
因为 $Z$ 的系数实，含奇数枚 $X$ 的混合矩为零。则
$$
 \boxed{\qquad
      -D_\pi\le
       \kappa_\pi(X,X,Y,Y)
       = \operatorname{Cov}_\pi(X^2,Y^2)-2mc
                                            \le3D_\pi .
       \qquad}                                                       \tag{1}
$$

在多项式逼近 $P$ 上，将 $x,y$ 的总次数齐次化为三元式。最高齐次项 $P_{\rm top}$ 在 $x>|y|$ 上非零，确实它是正数伸缩变量后除以最高次数幂的极限，仍在开管中非零，取纯虚参数再用齐次性。对固定实 $y$，关于 $x$ 的根全为实，齐次化变量不为零时只须作实缩放，等于零时可直接取最高项。故沿 $x$ 方向双曲，按 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，可写成
$$
              P(x,y)=c_0\det(H+xI+yB),
$$
$H,B$ 实对称，由最高项非零有 $\|B\|_{\rm op}\le1$。只取 $P(0,0)\ne0$ 的逼近，令 $A=H^{-1}$。对数的四次齐次项为
$$
               -\tfrac14\operatorname{tr}[(xA+yA B)^4].
$$
因此第一轴的 $-\partial_x^4\log P(0)/3$ 为 $2\operatorname{tr} A^4$。而 $-\partial_x^2\partial_y^2\log P(0)$ 为
$$
 \begin{aligned}
      &4\operatorname{tr}(A^3 B A B)+2\operatorname{tr}(A^2 B A^2 B)\\
      &\qquad= 2\sum_{ij}B_{ij}^2
          (a_i^3 a_j+a_j^3 a_i+a_i^2 a_j^2),
 \end{aligned}
$$
第二式取 $A$ 的对角基，特征值为 $a_i$。对任意实数 $a,b$，
$$
      -\tfrac12(a^4+b^4)
           \le a^3 b+b^3 a+a^2 b^2
           \le\tfrac32(a^4+b^4).
$$
左式移项得到 $(a+b)^2(a^2+b^2)/2$，右式由带权算术几何平均。又 $\sum_j B_{ij}^2\le1$，故混合式在
$[-2\operatorname{tr}A^4,6\operatorname{tr}A^4]$
内。传递对数在零点的导数给 (1)。

还可以保留左端的余量。上述矩阵计算给
$$
\begin{aligned}
   2\operatorname{tr} A^4-\partial_x^2\partial_y^2\log P(0)
    &=2\sum_i\left(1-\sum_j B_{ij}^2\right)a_i^4\\
    &\quad+\sum_{ij} B_{ij}^2(a_i+a_j)^2(a_i^2+a_j^2)
      \ \ge\ 8\sum_i B_{ii}^2 a_i^4 .
\end{aligned}
$$
另有 $-\partial_x^2\partial_y\log P(0)=-2\operatorname{tr}(A^3 B)$ 及
$-\partial_x^2\log P(0)=\operatorname{tr}A^2$。对角基上用 Cauchy 后取极限，得到
$$
             2c^2\le u[D_\pi+\kappa_\pi(X,X,Y,Y)] .
$$
因而 (1) 同时给 $c^2\le2uD_\pi$。

## 原图后验的代价

令 $\mu$ 为零场 $N$ 分量球面铁磁图，$f$ 归一到 $\mu X^2=1$，$D=1-\mu[X^4]/3$。只观察 $r$ 根横轴 $Y_j$ 的真实坐标和独立随机性，$1\le r<N$。其它 $N-r$ 根轴中含 $X$。令 $\pi$ 为终局后验，假设对每一根 $Y_j$ 都有 (1) 所用的逼近。置
$$
           S=\sum_{\ell=1}^N (s_f^\ell)^2,\qquad
           u=\pi X^2,\quad m_j=\pi Y_j,\quad
           c_j=\operatorname{Cov}_\pi(X^2,Y_j),\quad
           V=\operatorname{Var} u .
$$
这里 $S$ 用全部轴。则
$$
       \boxed{\qquad
          (N-4r)V
             \le 4rD+\operatorname{Cov}(u,\pi S)
                                     +2\mathbb E\sum_j m_j c_j .
             \qquad}                                                 \tag{2}
$$
事实上 $\mathbb E D_\pi=D+V$。由未读轴的共同转动对称，$\pi S=(N-r)u+\sum_j\pi Y_j^2$。全协方差对每根轴给出
$$
         \operatorname{Cov}(u,\pi Y_j^2)
             =-D-\mathbb E\kappa_\pi(X,X,Y_j,Y_j)-2\mathbb E m_j c_j.
$$
代入并使用 (1) 即得 (2)。特别当 $r=1,N\ge5$，只要找到一份报告使 $V$ 有正下界，且右边末两项的和至多为 $o(1)$，即得磁亏损的正下界。若逐份保持 $\pi S=\mu S$ 且 $c_j=0$，这两项均为零。这里没有要求 $m_j=0$，因为该条件会触及[锥方向的刚性](rigid.md#一根时间轴)。

## 一种细化的充分条件

在[确定剂量的末端](terminal.md#原图与终时条件)中，取单根 $Y$ 为所读块，$q_i=Y_i^2-1/N$。报告资料为 $\mathcal O$，记
$$
               u_0=\mathbb E[X^2\mid\mathcal O],\qquad
               V_0=\operatorname{Var}u_0,\qquad
               B=\tau n^{-1/2}.
$$
如该页的初值和动态条件成立，沿相同记录
$$
                V_0\ge c B,\qquad
             \operatorname{Var}\mathbb E[S\mid\mathcal O]=o_n(B).
                                                                    \tag{3}
$$
实际上第一式也可直接检测[一个有界正弦](rigid.md#细化确定剂量的代价)，把该处 $T$ 换成 $1-X^2$，初始响应为 $H_i/(4N)$。第二式用[两个读数的动态误差](terminal.md#低阶截断)，按系数 $N-1,1$ 相加 $X^2,Y^2$ 的预测。初值协方差相消，余下的括号积分是 $o_n(B)$。提前停止与截断两项用同一页的估计。

考虑 $\mathcal H\supseteq\mathcal O$，写 $\pi$ 为 $\mathcal H$ 的后验。假定 (1) 适用，且
$$
       \pi X^2=u_0,\qquad \pi[(X^2-u_0)Y]=0 .
$$
给定原报告，这只是对细化后的平均值有两个线性要求。于是 $V=V_0$，混合三阶项为零。若细化仅依赖 $Y$ 轴和独立种子，可以用 (2)，因为
$$
        \operatorname{Cov}(u,\pi S)
            =\operatorname{Cov}(u_0,\mathbb E[S\mid\mathcal O])
            \le \sqrt{V_0\,o_n(B)}=o_n(V_0).
$$
故在 $N\ge5$ 可推出所需的严格正下界。

甚至细化可使用其它轴，只要前述实锥逼近及两个线性要求成立。事实上在原报告中仍有
$\mathbb E[S\mid\mathcal O]=(N-1)u_0+\mathbb E[Y^2\mid\mathcal O]$。
因此将
$\operatorname{Cov}(u,\pi Y^2)=\operatorname{Cov}(u_0,\mathbb E[Y^2\mid\mathcal O])$
代入 (1) 的平均式，仍给相同结论。这一版还可将线性要求放宽成
$$
       e=\mathbb E[(u-u_0)^2],\qquad
       3e+2\mathbb E[m_1 c_1]
         +\left|\mathbb E[(u-u_0)
                     (\pi Y^2-\mathbb E[Y^2\mid\mathcal O])]\right|
                                  \le (N-4-\delta)V_0
$$
其中 $\delta>0$ 固定。确实此时 $\operatorname{Var}u=V_0+e$，后验预测的协方差另有左侧最后一项的有号值。

以上是对报告方案的要求，尤其没有从无迹报告本身推出锥稳定，也没有从只保留一枚读数的极点分解推出双约束。可直接实施的[另一组双约束](lock.md#代价)尚未保证取得原报告给出的信息量。
