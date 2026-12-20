# 二荷盒和次幂时三荷必须达到边界幂

三维最近邻铁磁 XY，取零场普通自由立方盒的热力学极限，固定 $\beta_\chi\le\beta\le\beta_m$。写 $o$ 为原点，$|x|$ 为最大范数，
$$
 \begin{gathered}
  K_m(x)=c(mo-mx),\quad k_m(r)=K_m(re_1),\quad
  G=K_1,\quad g=k_1,\quad K=K_2,\\
  X_R=\sum_{Q_R} G,\qquad Y_R=\sum_{Q_R} K,\qquad
  V(R)=R^3\sqrt{k_3(R)g(R)},\qquad w(R)=R^3 k_2(R).
 \end{gathered}
$$
以下为研究推导，待复核。

## 结论

有
$$
 \boxed{\quad
   Y_R=R^{o(1)}
        \quad\Longrightarrow\quad
   \limsup_{R\to\infty}\frac{\log V(R)}{\log R}=0 .
 \quad}                                                             \tag{1}
$$
因此存在一列趋于无穷的半径，在其上同时有
$$
      k_2(R)=R^{-3+o(1)},\qquad
      k_3(R)g(R)=R^{-6+o(1)},\qquad
      \frac{k_3(R)g(R)}{k_2(R)^2}=R^{o(1)} .
$$
若 $X_R=R^{3/2+o(1)}$，无需另加二荷假设，特别有
$$
            \liminf_{R\to\infty}
                     \frac{-\log k_3(R)}{\log R}=\frac92.             \tag{2}
$$
在 $\beta_\chi$，若 $k_3(R)g(R)\le C R^{-6-\epsilon}$ 或 $k_3(R)g(R)\le C R^{-\epsilon} k_2(R)^2$ 对某个固定 $\epsilon>0$ 及全部充分大的 $R$ 成立，则由 (1) 和[荷二增长判据](../../large-charge/chargecriterion.md)得到非高斯重构子列。没有假设普通二点有幂指数。结论未给出 (2) 的全极限，也未证明上述额外负幂。

总有 $V(R)\le w(R)\lesssim Y_R$，第一步是[反向核乘积界](../../switch/background.md#定理)，第二步用一范数球内 $K\ge k_2(R)$。若 $\limsup\log_R X_R>3/2$，直接用[三荷的纪录比较 (3)](temperature-peak.md#纪录比较)，上下端取同一温度，即得 (1)。以下处理剩余情形。

## 固定阶增量的一次比较

记 $a_P$ 为普通一荷远端系数。对整数 $m\ge0$ 置
$$
  r_m(i)=a_{(m+1)o-mi},\qquad
          \lambda_m(i)=\frac{r_m(i)}{K_m(i)},\qquad K_0=1.
$$
于是 $r_0=1,\ r_1=A,\ \lambda_1=t=A/G$。当 $m\ge1$，由[加一对标签的背景比较](../../xy-threshold/dormant/ladder.md#比较一个增量)有
$$
 0<\lambda_m(i)\le\lambda_{m-1}(i),\qquad
                    \lambda_m(i)\longrightarrow0 \quad(|i|\to\infty).
$$
确实在背景 $(m-1)(o-i)$ 上加 $o-i$，从 $o$ 到远端 $x$ 的核只降不升，除以 $G(x)$ 再送远即可。极限由[普通臂的零融合](../../xy-threshold/zero.md)给出。

对任意 $i,j$，
$$
 \boxed{\quad
       \lambda_m(i)-\lambda_m(j)
       \le \frac{m\,c((m+1)o-mi-j)\ r_{m-1}(j)}
                    {K_m(i)K_m(j)} .
 \quad}                                                             \tag{3}
$$
取两份流的荷表为 $(m+1)o-mi-x$ 及 $mo-mj$。差向有 $o+mj-mi-x$。反转通到 $x$ 的迹，若起点为 $o$，两份得到 $mo-mi$ 与 $(m+1)o-mj-x$，若起点是 $j$ 的一枚标号，得到 $(m+1)o-mi-j$ 与 $mo-(m-1)j-x$。对编号反转可逆，舍去像的连接限制，除以 $G(x)$ 送远就有 (3)。标签重合也适用。

## 边界指数下的全半径输入

设 $\limsup\log_R X_R\le3/2$。由 $G(x)\lesssim X_{|x|}/|x|^3$ 及[镜面折叠下界 (1)](../../xy-threshold/mirror.md#定理)，
$$
       g(R)\le R^{-3/2+o(1)},\qquad
       R g(R)\sum_{j=1}^R j g(j)\gtrsim1 .
$$
其中的和至多 $R^{1/2+o(1)}$，故 $g(R)=R^{-3/2+o(1)}$，$X_R=R^{3/2+o(1)}$。$K\le G^2$ 也给出 $Y_R=R^{o(1)}$。此外
$$
               A(x)=|x|^{-3/2+o(1)},\qquad K(x)=|x|^{-3+o(1)}.        \tag{4}
$$
为证此式，取 $X_{2^l}2^{-5l/4}$ 的历史纪录。因其对数为 $(l/4+o(l))\log2$，对每个充分大的 $n$，两侧距 $n$ 为 $o(n)$ 内都有这样的纪录。在纪录处从固定内尺度跳到 $l$，用[跨壳比较 (1)](transit.md#结论)得 $t(2^l e_1)\ge 2^{-o(l)}$。其加权平方和是 $2^{o(l)}$，因为 $K\le G^2,\ A\le G$。磁纪录给所需 $g(2^l)\gtrsim X_{2^l}/2^{3l}$，而 $\max_{j\le l} X_{2^j}/2^{3j/2}=2^{o(l)}$。由[一访位置比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)得到 (4) 第一项。

再由[近腿上界 (1)](residence-power.md#结论)知
$$
              \max_{j\le n}2^{-(n-j)/4}\sqrt{w(2^j)}
                          \ge 2^{-o(n)} .
$$
因 $\max_{j\le n}w(2^j)\le2^{o(n)}$，实现最大值的 $j$ 满足 $n-j=o(n)$。对每个固定 $\delta>0$，在 $\lfloor(1+\delta)n\rfloor$ 作同一选择，得到 $j\ge n$ 且 $\sqrt{w(2^j)}\ge2^{-o(n)}$。用 $k_2$ 递减补齐下界，再送 $\delta\downarrow0$，位置比较给 (4) 第二项。

## 用望远镜求和看三荷

若 (1) 在此情形不成立，则存在固定 $\epsilon>0$ 使 $k_3(R)\le R^{-9/2-\epsilon}$ 对充分大的 $R$ 成立。取 $m=2$。先设 $|i|,|j|\in[R,2R]$，二者关于一个坐标或面对角法向均离原点有同号的、至少 $c R$ 的投影，$c>0$ 固定。可选允许的镜面 $\vartheta$ 将 $o$ 与 $i,j$ 分开，三点离镜面皆至少 $c'R$。反射给
$$
  c(3o-2i-j)^2\le K_3(\vartheta o)\,
                       c(2i+j-2\vartheta i-\vartheta j)
                 \le 4K_3(\vartheta o)K(i-\vartheta i)G(j-\vartheta j).
$$
末步是[镜后加一枚同号端 (5)](harmonic-chart.md#反射后多放一个标签)，不要求 $i,j$ 相隔。代入 (3)、(4)，
$$
       |\lambda_2(i)-\lambda_2(j)|
           \le R^{-9/2-\epsilon/2+o(1)}
                     R^{-3/2+o(1)} R^{6+o(1)}
           =R^{-\epsilon/2+o(1)} .
$$
一般的两点用固定步数连接。先从每个点连到它的一个带号最大坐标轴上半径 $R$ 的点，使用同一坐标法向。两正交轴点用二者带号和为法向，相反轴之间经第三根正交轴。各步前述 $c$ 可取同一固定正数。由此该差界在全壳成立。

从 $i$ 开始，依次移至同一方向的 $2i,4i,\ldots$。因 $\lambda_2$ 在无穷远消失，几何求和得到 $\lambda_2(i)\lesssim |i|^{-\epsilon/4}$。于是
$$
         \frac{r_2(i)}{t(i)}
             =\frac{\lambda_2(i)K(i)}{t(i)}
             \le |i|^{-3-\epsilon/4+o(1)}
$$
在全格可和，违反[同点三荷发散 (1)](third-diagonal.md#结论)。这完成了 (1)、(2) 的证明。
