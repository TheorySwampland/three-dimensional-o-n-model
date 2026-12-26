# 同一标号出发的两条开迹的时间差

**原格研究推导，待复核。** 沿用[指数时间律](exponential.md)的假设 (1)、记号和极限次序。同取两份独立物理自旋，折叠成和角 $\alpha$、差角 $\delta$，两层配对分别读 $A,D$。按场边标号计数取一枚根 $\beta$，把从它出发的两条开迹的时间分别除以 $\chi$，记为 $A_\beta,D_\beta$。令 $J_\beta$ 为两条迹的另一端是相同标号的指示。归一化用
$$
                 E_\bullet f=\frac1{2\Lambda} E\sum_\beta f(\beta).
$$
总质量在体积极限为一。

## 结论

设 $a_h=h M'(h)/m\to a$。则
$$
 \boxed{\qquad
 E_\bullet f(J_\beta,D_\beta-A_\beta)
       \longrightarrow a f(1,0)
           +(1-a)\int_{\mathbb R} f(0,x)\,\tfrac12 e^{-|x|}\,dx .
 \qquad}                                                             \tag{1}
$$
可取任意有界连续 $f$。这里不用额外的斜率条件，$a=0$ 或 $1$ 仍然成立。特别地，给定重数、编号、根 $\beta$，若 $\phi_\beta(w)$ 为单层所读归一时间的条件特征函数，则对实数 $w$，
$$
             E_\bullet|\phi_\beta(w)|^2
                          \longrightarrow a+\frac{1-a}{1+w^2}.
$$
确实两层在这些条件下独立同律。式 (1) 未确定相同配偶情形的时间本身的分布。

## 纵向不等强下的横场耦合

周期盒中将[反向场试验](exponential.md#反向横场的二阶压强)改为
$$
 F_t(u,v,r)=
 \left\langle\exp\left(
 \frac t\chi\sum_i Y_i Y'_i+
 h\sum_i [u(Y_i-Y'_i)+v(Y_i+Y'_i)+r(X'_i-X_i)]
                                   \right)\right\rangle_h .
$$
对 $0<t<t_0$，$|u|,|v|,|r|\le\varepsilon$ 充分小、全为实数，有
$$
 \limsup_V\frac{\log F_t}{\Lambda}
 \le a_h r^2+\frac{u^2}{1+t}+\frac{v^2}{1-t}
       +\frac{2(1-a_h)ruv}{1-t^2}+C(\varepsilon^4+e).              \tag{2}
$$

为证，令 $h_1=h(1-r),\ h_2=h(1+r)$，$m_j=M(h_j)$，$c_j=m_j/(h_j\chi)$。纵向改场先付 $a_h r^2+O(\varepsilon^4)$。这里及下文 $M(h e^z)/m$ 在小复盘内一致有界，见[半平面估计](../conductance/frequency.md#终点方差的必要下界)，故纵场展开可用一致余项。写 $b=(v+u,v-u)^{\mathsf T}$，
$$
       L=\begin{pmatrix}1/c_1&-t\\-t&1/c_2\end{pmatrix},
              \qquad d=L^{-1} b .
$$
两份角分别平移 $w_j=md_j/m_j$。改场后的纵向强度为
$H_j=h_j\cos w_j+h b_j\sin w_j=h_j+O(h\varepsilon^2)$。在 $X$ 和 $X'$ 上分别减去 $M(H_j)$ 后，剩余的每条横向线性系数为
$$
         h b_j-h_j w_j+(t/\chi)m_{3-j}w_{3-j}
                              +O(h\varepsilon^3)=O(h\varepsilon^3).
$$
其余线性、双线性项同[所引 (7)](exponential.md#反向横场的二阶压强)，至多付 $C(\varepsilon^4+e)$。两个场 $H_1,H_2$ 不同时，任一交叉项仍可对指数展开的次数及位置作 Cauchy，分别用各自等场的 (4)、(6)，混合项的系数同该页分成一大一小两个因子。两个纵场的变化和取出的常数总共付
$$
   b^{\mathsf T}d-\frac12d^{\mathsf T}L d+O(\varepsilon^4)
                    =\tfrac12 b^{\mathsf T}L^{-1} b+O(\varepsilon^4).
$$
用 $c_1=1+(1-a_h)r+O(r^2)$ 和 $c_2=1-(1-a_h)r+O(r^2)$ 展开即得 (2)。

## 先积一层的颜色

在原图上给每条 $D$ 开迹记 $d_\gamma=e^{-tD_\gamma}$，给每条 $A$ 开迹记 $b_\eta=e^{tA_\eta}$，其中归一时间用迹作下标与用端点作下标含义相同。仍按[原图的带号时间](exponential.md#两个方向的时间差)读 $H_\delta,H_\alpha$，暂时把开迹全作第一色。每条开迹可保持第一色或改为第二色，后者在已取出的带号时间以外还分别给因子 $d_\gamma$ 或 $b_\eta$。每枚场腿的颜色矩阵为
$$
         \begin{pmatrix}1&u\\v&r\end{pmatrix}
$$
行指标按 $A$，列指标按 $D$。确实 $2\sin\alpha\sin\delta=X'-X$。于是
$$
       F_t=E\left[e^{t(H_\delta-H_\alpha)/(2\chi)} Z\right],         \tag{3}
$$
其中 $Z$ 为上述颜色权之和。后面只用 $u=v=\varepsilon$、$r=\sigma\varepsilon$，$\sigma=\pm1$。即使在负号时也须对 (3) 内部取对数。

对一条 $D$ 迹，它两端相邻的 $A$ 迹若改色指标为 $i,j\in\{0,1\}$，先积掉这条 $D$ 迹的颜色给矩阵
$$
     \begin{pmatrix}
        1+\varepsilon^2 d & \varepsilon+\sigma\varepsilon^2 d\\
        \varepsilon+\sigma\varepsilon^2 d &\varepsilon^2(1+d)
     \end{pmatrix},
                 \qquad d=d_\gamma .
$$
各项严格正，因为 $0<d\le1$。取出 $(1+\varepsilon^2d)\varepsilon^{i+j}$ 后记剩余矩阵为 $B(d)$，则
$$
 B_{00}=1,\qquad B_{01}=B_{10}=\frac{1+\sigma\varepsilon d}{1+\varepsilon^2 d},
                     \qquad B_{11}=\frac{1+d}{1+\varepsilon^2d}\ge1 .
$$
现在各条 $A$ 迹可独立以概率 $p_\eta=\varepsilon^2 b_\eta/(1+\varepsilon^2 b_\eta)$ 改色，再乘 $B$ 的读数。式 (3) 中 $E(H_\delta-H_\alpha)=0$，对数 Jensen 给 $\log F_t\ge E\log Z$。

每对重复的迹给一个单独分量。其 $B$ 因子的期望恰为 $1+p_\eta(B_{11}(d_\gamma)-1)$，单独保留。其他 $D$ 迹都与两条不同的 $A$ 迹相邻，故再对这些 $A$ 迹的改色作对数 Jensen，丢掉 $B_{11}$ 的非负对数。于是
$$
 \begin{aligned}
  \log Z\ge{}&
      \sum_\gamma\log(1+\varepsilon^2 d_\gamma)
                 +\sum_\eta\log(1+\varepsilon^2 b_\eta)\\
    &+\sum_{(\gamma,\eta)\text{ 重复}}
              \log[1+p_\eta(B_{11}(d_\gamma)-1)]\\
    &+\sum_{\beta:J_\beta=0}
          p_{\eta(\beta)} (1-p_{\eta(\beta^*)})
                  \log B_{01}(d_{\gamma(\beta)}).                  \tag{4}
 \end{aligned}
$$
这里 $\gamma(\beta),\eta(\beta)$ 为相应层从 $\beta$ 出发的迹，$\beta^*$ 为 $\gamma(\beta)$ 的另一个标号。末行在 $\sigma=-1$ 时可以是负的，使用的是两个 $A$ 色恰有一个改变的真实概率。

## 二阶和三阶的比较

按[单层指数律 (2)](exponential.md#开迹律)，根时间 $(D_\beta,A_\beta)$ 紧，两个边缘极限都是均值一的指数。沿任意共同聚点记 $(J,D,A)$ 为其与 $J_\beta$ 的联合极限，$\mathbb E$ 表示此概率。它对交换 $D,A$ 不变，且 $\mathbb E J=a$，由[配偶概率矩](../../lee/partner.md#两次独立配对)。可同时取 $\eta(\beta^*)$ 的时间的聚点，它的边缘也为指数，因为 $\beta\mapsto\beta^*$ 是排列。

先固定 $t,\varepsilon$ 过极限。对 (4) 中期望除以 $\Lambda$，第一行下极限至少为
$$
 \mathbb E\big[\log(1+\varepsilon^2 e^{-tD})
                   +\log(1+\varepsilon^2 e^{tA})\big]
     =\frac{\varepsilon^2}{1+t}
                      +\frac{\varepsilon^2}{1-t}+O(\varepsilon^4).
$$
只需下极限，也可直接用线性增长测试。以下缩小 $t_0<1/2$，故极限中的 $\mathbb E e^{2tA}$ 有界。第二行、第三行在 $\varepsilon$ 固定时是根的有界连续测试，分别按每对一次及每标号一次计。第二行给
$$
                    \varepsilon^2\mathbb E[J e^{t(A-D)}]
                                         +O(\varepsilon^4).
$$
第三行给
$$
                 2\sigma\varepsilon^3\mathbb E[(1-J)e^{t(A-D)}]
                                         +O(\varepsilon^4).
$$
确实在极限律上用
$\log B_{01}(d)=\sigma\varepsilon d+O(\varepsilon^2)$、
$|p_\eta-\varepsilon^2 b_\eta|\le\varepsilon^4 b_\eta^2$，两条相邻 $A$ 迹的乘积用 Cauchy 即可。这里没有对趋于极限前的正指数矩作任何一致假设。

与 (2) 的二次项比较，得 $\mathbb E[J e^{t(A-D)}]\le a$。交换对称给反向不等式，且等号迫使 $J=1$ 上 $D=A$。再比较两个 $\sigma$ 的三次项，得
$$
               \mathbb E[(1-J)e^{t(A-D)}]
                            =\frac{1-a}{1-t^2}.
$$
上述推导对每个小正 $t$ 均适用。两侧指数矩的唯一性证明 (1)。整个论证可在先固定场、再选任意充分大周期盒的对角列上进行，所需压强上界只须对可数个趋零的 $\varepsilon$ 和稠密的 $t$ 同时成立，故也给出逐次上下极限的结论。
