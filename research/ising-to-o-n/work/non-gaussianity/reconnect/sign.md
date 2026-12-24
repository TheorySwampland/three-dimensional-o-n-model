# 同色团簇的分离与异色团簇的真交

**研究推导，待复核。** 固定整数 $N\ge3$，沿[牛顿平台](../plateau/selector.md)所用的 W 和可积二荷纪录，仍在三维最近邻模型的周期磁化率端点 $\beta_*$。实际只须该页的 $K_0=0$、$\alpha>0$、$G^2$ 局部可积和磁高斯极限，最后的正下界另取 $G>0$。先在偶周期图做全部构造。下文格距上极限总是在热力学上极限后取，用 $\limsup_R$ 合写。下极限同理。

## 两轴的独立符号

以 $X,Y$ 表两根正交实轴，各含 $\sqrt2$。令 $n=R^3,\ m=nb_R$。给定所有轴的绝对值，逐轴独立按[一色团簇](cluster.md#三个量用同一份团簇)选边。给定绝对值与所选的全部边，$X,Y$ 两轴分别在各块 $c,d$ 上取独立等概符号 $\sigma_c,\tau_d$。对实光滑紧支窗 $f$，置
$$
 u_c(f)=\frac1{n\sqrt{g_R}}\sum_{i\in c}|X_i|f(i/R),
    \qquad v_d(f)=\frac1{n\sqrt{g_R}}\sum_{j\in d}|Y_j|f(j/R).
$$
于是磁窗 $X(f)=\sum_c \sigma_c u_c(f)$，$Y(f)=\sum_d\tau_d v_d(f)$。所有固定阶下 $\sum_c u_c(f)^2,\sum_d v_d(f)^2$ 都有界，因为它们是磁窗平方的条件均值。

取非负光滑紧支近似单位 $\eta_{\epsilon,x}$，以 $x$ 为中心。对实光滑紧支 $h$，写
$$
 \begin{aligned}
  L_{cd}(h)&=\frac1m\sum_{i\in c\cap d}|X_i Y_i|h(i/R),\\
  M^{XY}_{\epsilon,cd}(h)
          &=\alpha\int h(x)u_c(\eta_{\epsilon,x})v_d(\eta_{\epsilon,x})\,dx .
 \end{aligned}
$$
$M^{XX}_{\epsilon,cc'}$ 把第二轴也换成第一轴，仍用同一份团簇。则
$$
 \boxed{\quad\lim_{\epsilon\downarrow0}\limsup_R\mathbb E\left[
      \sum_{c\ne c'}|M^{XX}_{\epsilon,cc'}(h)|^2+
      \sum_{c,d}|L_{cd}(h)-M^{XY}_{\epsilon,cd}(h)|^2\right]=0 .\quad} \tag{1}
$$

确实，[单轴平方的恢复](../thickness/square.md#总平方半径为一时)使 $\alpha\int h(x) X(\eta_{\epsilon,x})^2dx$ 在给定 $|X|$ 后的方差均值按此次序趋零。多给出各轴绝对值与选边后，条件方差的均值只减。对剩下的独立符号取方差，恰得第一项的两倍。第二项是对异色式
$$
       \frac1m\sum_i h(i/R)X_iY_i
             -\alpha\int h(x)X(\eta_{\epsilon,x})Y(\eta_{\epsilon,x})dx
                  \longrightarrow0
$$
先在给定资料下对符号取均方。该式直接由[无迹张量的 Wick 投影](../frequency/residual.md#等式)和 $K_0=0$，或由两根斜轴的平方差得到。

## 任意小团簇的总贡献

固定光滑非负紧支窗 $f_0$，在 $f,h$ 的支撑邻域上不小于一。写 $C_\delta=\{c:u_c(f_0)\le\delta\}$，$D_\delta$ 类同。则
$$
 \boxed{\begin{aligned}
   &\lim_{\delta\downarrow0}\limsup_R
       \mathbb E\left[\left(\sum_{c\in C_\delta}u_c(f)^2\right)^2\right]=0,\\
   &\lim_{\delta\downarrow0}\limsup_R
       \mathbb E\sum_{c\in C_\delta\ \text{或}\ d\in D_\delta}|L_{cd}(h)|^2=0.
 \end{aligned}}                                                       \tag{2}
$$

第一式还有如下直接证法。取光滑非负 $\chi$，在 $f$ 支撑的一个较小邻域等于一，支撑的闭邻域仍有 $f_0\ge1$。对一切充分小的 $\epsilon$ 由非负性有 $|u_c(f)|\le C\int\chi(x)u_c(\eta_{\epsilon,x})dx$。令
$$
        S(x,y)=\sum_{c\in C_\delta}
                     u_c(\eta_{\epsilon,x})u_c(\eta_{\epsilon,y}).
$$
用 Cauchy 得
$$
 \begin{aligned}
  \left(\sum_{c\in C_\delta}u_c(f)^2\right)^2
    &\lesssim\iint \chi(x)\chi(y)S(x,y)^2dx\,dy\\
    &=\alpha^{-2}\sum_{c,c'\in C_\delta}
                          |M^{XX}_{\epsilon,cc'}(\chi)|^2 .
 \end{aligned}
$$
非对角可用 (1)。固定 $\epsilon$ 时，右侧对角至多
$C_\epsilon\delta^2\sum_c u_c(f_0)^2$。因此先选足够小但固定的 $\epsilon$，再送 $\delta$ 到零，即得第一式。这里所需的 $f$ 也可换成任何固定有界窗，只须支撑保持在上述内区。

对第二式，固定小 $\epsilon$，将 $h$ 支撑的稍大邻域用支在 $f_0\ge1$ 内的非负光滑紧支窗 $l$ 覆盖，使其中 $l\ge1$。于是
$$
  \sum_{c\in C_\delta,d}|M^{XY}_{\epsilon,cd}(h)|^2
       \le C_\epsilon\left(\sum_{c\in C_\delta}u_c(l)^2\right)
                                      \left(\sum_d v_d(l)^2\right).
$$
右侧均值可由第一式送到零。交换两轴，再用 (1) 即可。

## 正量的真交

取 $h\ge0$ 非零。有
$$
          \lim_R\mathbb E\sum_{c,d} L_{cd}(h)^2
             =\alpha^2\iint h(x)G(x-y)^2h(y)\,dx\,dy>0.              \tag{3}
$$
这是异色张量的二阶矩。其左侧和式有统一二阶界，由条件 Jensen 及原张量的四阶界得到。由 (2)，可取固定 $\delta>0$，只保留 $u_c(f_0),v_d(f_0)>\delta$ 的块对，和式均值仍有正下界。所留块对数由 $\delta^{-4}\sum_c u_c(f_0)^2\sum_d v_d(f_0)^2$ 上控，故截到足够大的常数仍保留正量。再用 Cauchy，存在固定 $a,\delta>0$ 使
$$
 \boxed{\quad
 \liminf_R\Pr\{\exists c,d:\ u_c(f_0)>\delta,\ v_d(f_0)>\delta,\
                                        L_{cd}(h)>a\}>0 .
       \quad}                                                        \tag{4}
$$
$L$ 只数同一格点上两色的实际交集，未以固定相对厚度的相遇代替。与此同时，(1) 使同色任意两枚不同块的平滑交量最大值在二阶均方趋零。两色的选边依赖各自的绝对值，故 (4) 还不能直接转为同色两块的相遇。

## 旋转后的单轴读数

令 $F_\epsilon(a;h)$ 取[单块读数](../thickness/square.md#单块可计算的读数)的单轴版本，输入为平方半径 $a$，仍含该页的 $\alpha/2$。对固定角 $\theta$，令 $p=\cos\theta,\ q=\sin\theta$，
$$
      a_i=\tfrac12 X_i^2,\quad b_i=\tfrac12 Y_i^2,\qquad
      a_i^\theta=p^2 a_i+q^2 b_i
                       +pq |X_iY_i|\sigma_{c(i)}\tau_{d(i)} .
$$
对同一份原图资料，
$$
       F_\epsilon(a^\theta;h)
          -p^2 F_\epsilon(a;h)-q^2 F_\epsilon(b;h)
          -p q\sum_{c,d} L_{cd}(h)\sigma_c\tau_d
                          \longrightarrow0                           \tag{5}
$$
按 (1) 次序在二阶均方收敛。确实分别用单轴恢复换成实际平方，展开后仅余 (1) 的异色差。因而给定绝对值与两色选边后，左侧第一项对全部符号的展开中，除常数和一枚 $\sigma_c$ 配一枚 $\tau_d$ 外的系数平方和的均值趋零。若 $h\ge0$，这份读数同时对输入 $a^\theta$ 逐点递增。这里并未将 $\sigma_c\tau_d$ 当作彼此独立的符号。
