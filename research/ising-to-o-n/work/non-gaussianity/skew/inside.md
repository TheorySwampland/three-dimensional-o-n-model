# 块内真空圈的补偿占用由闭支撑确定

**研究推导，待复核。** 采用[给定磁块的圈汤](loop.md#结论)的全部假设和全空间底表平均极限，固定有限整数 $N\ge3$。记 $X$ 为所取轴的牛顿磁场，$\mathcal S_X$ 为同色圈的非零空间占用点表，$\nu=\mathcal L_0/2$。一枚占用 $L$ 的支撑记为 $K_L$，直径记为 $d_L$。对磁块 $c$ 写 $E_c=\operatorname{supp}c$。圈归属标号在格点按所在的开块一同取限。

## 结论

几乎处处对每枚非零磁块 $c$，
$$
 \boxed{\begin{gathered}
      L\in\mathcal S_X\text{ 属于 }c
       \quad\Longleftrightarrow\quad K_L\cap E_c\ne\varnothing
       \quad\Longrightarrow\quad K_L\subset E_c ,\\
              E_c=\overline{\bigcup_{L\text{ 属于 }c}K_L}.
 \end{gathered}}                                                     \tag{1}
$$
对固定实光滑紧支窗 $h$ 及二进 $r\downarrow0$，有
$$
  \boxed{\quad
      \sum_{\substack{L\text{ 属于 }c\\d_L>r}} L(h)
      -\int_{\{K_L\cap E_c\ne\varnothing,\ d_L>r\}}
                                     L(h)\,\nu(dL)
                      \longrightarrow M_c(h)
            \quad\text{几乎处处}.
        \quad}                                                      \tag{2}
$$
$M_c(h)$ 是给定该块时 $P_X(h)=\tfrac12{:}X^2{:}(h)$ 的条件均值。它由 $E_c$ 可测确定，见[形状恢复](shape.md#结论)。若 $h$ 非负且在 $E_c$ 一点严格正，则上式两项分别都发散，增长速度为 $r^{-1/2+o(1)}$。结论对可数多固定窗可同时成立。这里没有把支撑相交于同一磁块的两枚圈说成能由有限条相交的圈接通。

## 一根轴的平方与原圈表

先不选块。按[圈汤的极限](../saturation/loop/soup.md)，各轴的 $\mathcal S_X$ 是相互独立的 Poisson 表，强度为 $\nu$。该文允许同时保留任意固定数 $n$ 的普通桥。每个固定 $n$ 下已得到的极限边缘因此也在本页的平均极限内保持。记
$$
     S_X(h)=\int L(h)\,(\mathcal S_X-\nu)(dL).
$$
按二阶均方定义，因圈的二访公式给
$$
      \int L(h)^2\,\nu(dL)
             =\tfrac12\iint h(x)G(x-y)^2 h(y)\,dx\,dy
             =\mathbb E P_X(h)^2 .
$$

实际联合极限满足
$$
                    P_X(h)=S_X(h).                                 \tag{3}
$$
首先在不同轴上有 $P_X-P_Y=S_X-S_Y$，因为格点真实平方差恰是两色占用差，再用[余图的平方 (2)](soup.md#带旧圈时的基本读数)。给定无色圈表以后，颜色独立，删去局部读数很小的圈的二阶误差只用剩下的平方尾上界。该尾在格距极限后与参考平方尾一致，由带两枚标记的圈公式和[独立染色](../coloring/limit.md#同一份编号)得到。

其次 $X$ 与 $\mathcal S_Y$ 独立。事实上取有序互异的有限多枚 $Y$ 圈、各加两次标记后删掉它们，只在剩余底图读 $X$。再把它们全放回 $Y$ 不影响 $X$，所以[指定圈独立 (1)](soup.md#设置和结论)给出所需的各个阶乘矩。和[去掉标记的权](../saturation/loop/soup.md#去掉两枚标记的权)一样可读整份非零占用表。于是
$$
        \mathbb E[P_X(h) S_X(h)]
              =\mathbb E[P_X(h)(P_X(h)-P_Y(h))]
              =\mathbb E P_X(h)^2 .
$$
两边二阶范数相同给 (3)。在按固定局部磁质量门槛选块的阶乘取样上也可保留该等式，因为关于原实验的权是门槛计数，有统一各阶矩。

## 条件平均后的补偿

以下先固定按门槛取一枚块 $c$，让 $\mathcal A_c$ 由 $c$ 及该块内部的同色圈表生成。按[保留内部试验 (3)](loop.md#允许一并保留的资料)，在给定 $\mathcal A_c$ 后，块外的有号场是支撑外的狄利克雷场。块号独立公平，故
$$
    \mathbb E[P_X(h)\mid\mathcal A_c]
        =M_c(h)
        =\lim_{l\downarrow0}\frac12\int h(x)
             \big[c_l(x)^2-R_c(\eta_{l,x},\eta_{l,x})\big]dx,
                \qquad R_c=G-G_{\mathbb R^3\setminus E_c}.
                                                                    \tag{4}
$$
右侧按一次平均收敛，先取平滑平方再作条件平均即可。这个极限确实不读 $\mathcal A_c$ 中的内部圈资料。

对 $r>0$，
$$
      \int_{d_L>r} L(|h|)\,\nu(dL)\le C r^{-1}\|h\|_1,\qquad
      \int_{d_L\le r} L(h)^2\,\nu(dL)
                         \le C r\|h\|_\infty\|h\|_1.                \tag{5}
$$
以 $L(|h|)$ 上的时间点作根，无根权 $1/t$ 消去，余下的时长密度为 $C t^{-3/2}dt$，给定时长为返回该点的普通布朗桥。返回桥直径超过 $r$ 有 $C e^{-c r^2/t}$ 上界，只看前半、后半并用位移高斯尾即可。直径至多 $r$ 时有 $C e^{-c t/r^2}$ 上界，把前半拆成长度 $r^2$ 的独立增量，每个增量都须至多 $r$。前半桥相对普通运动的密度至多 $2^{3/2}$。第二式再给一份 $L(|h|)\le t\|h\|_\infty$，积分即得。

在 (3) 中将补偿积分限到 $d_L>r$。按 (5) 原实验的二阶误差为 $O(\sqrt r)$，相应选块实验的一次误差也为 $O(\sqrt r)$，用门槛计数和 Cauchy。给 $\mathcal A_c$ 作条件平均时，[块外 Poisson 律 (1)](loop.md#结论)精确消去 $K_L\cap E_c=\varnothing$ 的参考项。留下的就是 (2) 的左边。误差沿二进半径可和，故有 (2)。

## 支撑外没有属于该块的圈

取非负光滑紧支 $h$，先在 $\operatorname{dist}(\operatorname{supp}h,E_c)>0$ 的样本上看 (4)。此时
$$
             M_c(h)=-\tfrac12\int h(x)R_c(x,x)\,dx
                   =-\int_{K_L\cap E_c\ne\varnothing}L(h)\,\nu(dL).
                                                                    \tag{6}
$$
确实对 $x,y$ 离 $E_c$ 有正距的点，
$$
               R_c(x,y)=\mathbb E_x[
                    \mathbf1_{\{\tau<\infty\}}G(B_\tau-y)],
                    \qquad \tau=\inf\{t:B_t\in E_c\}.
$$
由强 Markov 性即可。在紧含于支撑外的区域，这份核局部有界且在两个变量分别调和，故取连续版本，包括对角。也可直接用内球 Poisson 核给两个变量逐个作平均。于是 (4) 第一个平方项最终为零，第二个给 (6) 第一式。再在参考圈上按 $L(h)$ 作根，返回 $x$ 以前已碰 $E_c$ 的时间积分就是该核对角，给第二式。

结合 (2)、(6) 及单调性，得到属于 $c$ 的圈在 $h$ 上的占用全为零。对可数个窗穷竭支撑外部，得到所有这些圈的支撑均在 $E_c$ 内。反向，块外同色圈均不碰 $E_c$，由[条件 Poisson 律 (1)](loop.md#结论)即得。这证明 (1) 第一行。

## 每个开邻域的发散量

以下 $h$ 在 $E_c$ 一点附近有正下界，非负光滑紧支。记
$$
                 D_r(h)=\int_{K_L\cap E_c\ne\varnothing,\ d_L>r}
                                                 L(h)\,\nu(dL).
$$
在固定紧区内，$E_c$ 的 $s$ 邻域的体积至多 $C_\epsilon s^{1/2-\epsilon}$，在上述正下界的小球内则至少 $c_\epsilon s^{1/2+\epsilon}$，任意 $\epsilon>0$ 都成立。第一式由[盒数上界](dimension.md#结论)，第二式只用小球内的正磁量和每枚小球的磁量上界。于是从 $s<d_L\le2s$ 的贡献计算，在 (5) 首式将 $h$ 限于 $E_c$ 的 $2s$ 邻域即可，得 $C_\epsilon s^{-1/2-\epsilon}$。按二进层相加给同阶的 $D_r(h)$ 上界。

另一方面，对于 $x$ 离 $E_c$ 不超过 $s$ 而不在其中，取距离不超过 $2s$ 的 $z\in E_c$。在 $B(z,s)$ 内有一份支撑在 $E_c$ 上的概率测度 $\sigma$，满足 $\|G\sigma\|_\infty\le C|\log s|/s$，见[支撑取值](dimension.md#直接传到支撑上的零值)。由首次击中 $E_c$ 或牛顿能量投影，
$$
            R_c(x,x)\ge \frac{G\sigma(x)^2}{G(\sigma,\sigma)}
                                 \ge\frac{c'}{s|\log s|}.
$$
例如对 $\eta_{l,x}$ 用 $R_c$ 是正交投影的二次型、而 $G\sigma$ 落在该投影空间中作 Cauchy，再令 $l\to0$ 即得。

固定 $\theta<1$ 接近一，取 $s=r^\theta$。在 $h$ 有正下界的球内，只看距 $E_c$ 大于 $r$ 但至多 $s$ 的点。对充分小的 $\epsilon>0$，$\theta(1/2+\epsilon)<1/2-\epsilon$，故所留体积至少 $c_\epsilon s^{1/2+\epsilon}$。在这些位置作根时，任何命中 $E_c$ 的圈直径都大于 $r$，于是由 (6) 所用的对角公式，
$$
                     D_r(h)\ge c_\epsilon
                               s^{-1/2+\epsilon}/|\log s| .
$$
令 $\theta$ 逼近一并令 $\epsilon\downarrow0$，合并上界即得 $D_r(h)=r^{-1/2+o(1)}$。由 (2) 另一份和也一样。因直径在某个固定正数以上的圈在紧支窗上的占用和按 (5) 几乎处处有限，故每个这样的开邻域都包含无穷多枚属于该块的非零圈。用可数个小球内窗，按门槛取样穷竭非零块，即得 (1) 第二行。
