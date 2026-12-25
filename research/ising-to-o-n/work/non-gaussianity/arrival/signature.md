# 同一份源桥上改变签名时的线性公式

**研究推导，待复核。** 在[一份角流的随机散度](divergence.md)中，固定真实源桥和所有内部边签名，更换源边的签名。电荷表上的一阶读数在这一共同抽样中分成三项。一项由内部边和无向重数决定，一项读取源端计数，最后一项是新签名贡献的噪声。三项渐近联合高斯。与[沿时间的转移](dynamics.md)不同，这里不按给定的跳率另作 Markov 过程。

## 设定

采用[给定半径的磁窗](dynamics.md#条件极限)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W、可积二荷牛顿纪录、$f$、$Z_g$、$p,\nu,P$ 及依次取极限的约定。实场为 $t(Z_f+Z_f^-)$。按[角流的标记](divergence.md#只给散度)抽 $y,k,\sigma$ 和内部各边副本的 $\epsilon$。内边分配双向严格正，各次试验保持不变。记 $\mathcal K$ 为 $y,k$ 和所有内部边签名生成的信息。取光滑实表 $m$，在 $\operatorname{supp} f$ 上 $|m|\le1-\delta$，$\delta>0$。每个源端副本 $b$ 用独立均匀变量 $U_b$，
$$
       a_i=(1+m(i/R))/2,\qquad
       \epsilon_b(m)=2\mathbf1_{\{U_b\le a_{i_b}\}}-1 .
$$
它们及内边签名给电荷表 $n(m)$。记 $\mathcal U_m$ 是按此分配的[系数取像](coherent.md#波函数和电荷律)。具体地，正负两个源系数为 $a_i t b_i,(1-a_i)t b_i$，$b_i=r_i f(i/R)/(R^3\sqrt{g_R})$。和上式不带下标的副本编号 $b$ 区分。写
$$
 \begin{aligned}
     A_h&=(Z_{fh}-Z^-_{fh})/2,\qquad
     T_h=(Z_{fh}+Z^-_{fh})/2,\qquad B_h(m)=(\mathcal U_m A_h)(n(m)),\\
     N(v)&=\sum_{b\text{ 为源端}} v(i_b/R),\qquad
     K(v)=\frac{N(v)-\widehat N(v)}{2t},\\
     \xi_m(v)&=\frac1{2t}\sum_{b\text{ 为源端}}
                          (\epsilon_b(m)-m(i_b/R))v(i_b/R).
 \end{aligned}
$$
帽表示给定全部平面外坐标 $y$。特别 $\widehat N(v)=2t\widehat T_v$。

## 结论

取 $Z_h^*=\mathbf E[B_h(0)\mid\mathcal K]$。对任意固定有限组光滑 $h,m$，有
$$
    \boxed{\qquad
       B_h(m)= Z_h^*+K(mPh)+\xi_m(Ph)+o_{L^2}(1).
      \qquad}                                                       \tag{1}
$$
三组线性读数 $Z^*,K,\xi$ 联合趋于彼此独立的中心高斯场。可以随同任意模至多一的 $y$ 的函数取聚点，三个极限场均与该函数的极限联合独立。协方差为
$$
    \boxed{\begin{aligned}
       \mathbf E Z_h^* Z_l^*&\ \longrightarrow\
                           \tfrac12\langle h,(P-P^2)l\rangle_\nu,\\
       \mathbf E K(v)K(w)&\ \longrightarrow\ \tfrac12\int vw\,d\nu,\\
       \mathbf E \xi_m(v)\xi_{m'}(w)&\ \longrightarrow\
               \tfrac12\int vw\,(1-|m-m'|-mm')\,d\nu .
    \end{aligned}}                                                  \tag{2}
$$
这里的绝对值来自用同一份 $U_b$ 耦合各个偏置。若各个试验重新独立给签名，则其噪声条件独立，在极限中也独立。即使同时读取多次更换后的电荷，第一项也保持同一份。

## 固定偏置的条件计数

以下令 $q=Ph$，$N_i^\pm$ 为格点 $i$ 上两种源端签名的个数。按[两份有向重数](divergence.md#只给散度)，在给定 $y,n=n(m)$ 下，它们由两个独立同分布的 $C_n$ 正项抽样相加得到。用横线表示给定 $y,n$ 后的条件期望，则
$$
       \bar N_i^+=2a_i t b_i C_{n-e_i}/C_n,\qquad
       \bar N_i^-=2(1-a_i)t b_i C_{n+e_i}/C_n.                      \tag{3}
$$
对于只依赖 $y,n$ 的任意实权 $c_i^\pm$，
$$
   \overline{\left(\sum_{i,\pm} c_i^\pm
                             (N_i^\pm-\bar N_i^\pm)\right)^2}
                         \le 4\sum_{i,\pm}(c_i^\pm)^2\bar N_i^\pm .
                                                                    \tag{4}
$$
确实单份 $C_n$ 中，同种源的系数独立变化时有[实稳定性](coherent.md#二阶核与无零点)。由[对数二阶导数的符号](../slow/array.md#实稳定多项式的一项微分界)，不同点同号计数的条件协方差非正，同点方差不超过均值。两个独立样本相加后仍然成立。将和式按源号及系数正负分四组即得 (4)。

固定偏置时把 $(\mathcal U_m A_h)(n)$ 写成 $B(n)$，定义
$$
      \mathfrak e_i(n)= B(n+e_i)-B(n)-q(i/R)/t .
$$
[单步均方 (3)](dynamics.md#取像及单步)与 (3) 给出
$$
   \mathbf E\sum_i\big(\bar N_i^- \mathfrak e_i(n)^2+
                               \bar N_i^+ \mathfrak e_i(n-e_i)^2\big)=o(1).   \tag{5}
$$
的确两份系数相乘后平移第二项的表，两个偏置系数之和为一。所引单步证明同样适用于逐点变化的 $a_i$，只须它们在支撑上统一避开零与一。整函数紧集的无零和取值二阶核不变，对数二阶界中把 $1/t_\pm$ 换成 $2/(\delta t)$ 即可，具体用每点均数乘 $1/(a_i t)^2$ 或 $1/((1-a_i)t)^2$ 求和。因此 (5) 也对沿同一线段的全部偏置一致。

## 扣去显式的源端项

记
$$
     H_m=B_h(m)-\frac1{2t}
          \left[\sum_{b\text{ 为源端}}\epsilon_b(m)q(i_b/R)
                                      -\widehat N(mq)\right]
             =B_h(m)-K(mq)-\xi_m(q) .
$$
固定 $\mathcal K$，将格点 $i$ 的某一枚源端从负号换成正号，$n$ 从负号时的表 $n^-$ 变为 $n^-+e_i$，$H_m$ 的差是 $\mathfrak e_i(n^-)$。由独立签名的方差张量化，
$$
      \mathbf E\operatorname{Var}(H_m\mid\mathcal K)
                \le \mathbf E\sum_i a_i N_i^-\mathfrak e_i(n)^2=o(1)
$$
其中负号计数已经包含该端原为负号的概率 $1-a_i$。最后用 (5)。

剩下要比较各偏置下 $\mathbf E[H_m\mid\mathcal K]$ 的变化。沿从零到 $m$ 的直线，点号表对线段参数求导。固定表 $n$ 时直接微分 $C_n$ 的分子分母，得
$$
   \dot B(n)=-\tfrac12\sum_i\dot a_i
       \left[\frac{\bar N_i^+}{a_i}(B(n)-B(n-e_i))
             +\frac{\bar N_i^-}{1-a_i}(B(n+e_i)-B(n))\right].
$$
另一方面，对给定 $\mathcal K$ 后的签名概率求导，等于逐副本把负号换成正号的差乘 $\dot a_i$。对每个差，分别用处在正号、负号时的读数表达，再取平均。加上上式及 $\dot m=2\dot a$ 给
$$
 \begin{aligned}
   \frac d{d s}\mathbf E[H_m\mid\mathcal K]
      =\mathbf E\left[
        \frac12\sum_i\dot a_i
        \left(\frac{N_i^+-\bar N_i^+}{a_i}\mathfrak e_i(n-e_i)
             +\frac{N_i^--\bar N_i^-}{1-a_i}\mathfrak e_i(n)\right)
                 -2\big(\mathcal U_m T_{\dot a q}
                                     -\widehat T_{\dot a q}\big)
                                     \,\middle|\,\mathcal K\right].
 \end{aligned}                                                       \tag{6}
$$
$s$ 为线段参数。末项中 $\mathcal U_m$ 在当前 $n(m)$ 取值。给定 $\mathcal K$ 时签名种数有限，所以上述微分无无穷求和问题。

右边和项的二阶范数由 (4)、(5) 和 $\delta>0$ 一致趋零。末项由[纵向预测 (2)](dynamics.md#条件极限)和等距性为 $O(1/t)$。沿线积分并用二阶范数的三角不等式，得
$$
    \left\|\mathbf E[H_m\mid\mathcal K]
          -\mathbf E[H_0\mid\mathcal K]\right\|_2=o(1).
$$
因签名公平时 $\mathbf E[H_0\mid\mathcal K]=Z_h^*$，(1) 得证。

## 分离三份高斯场

先看 $K$。固定 $t$，在[单份计数](divergence.md#给定全部无向重数)中把源边乘 $e^{zv_i}$，得到物理场改为 $f e^{zv}$ 的配分比。对数二阶导数给
$$
         \widehat{\operatorname{Var}}N(v)
                  =2t\widehat T_{v^2}
                           +4t^2\widehat{\operatorname{Var}}T_v .
$$
由普通磁极限和纵向预测即得 (2) 第二行，且 $N(v)/(2t^2)\to\int v\,d\nu$ 于二阶均方。该计数收敛也允许连续紧支测试，按总量和一致逼近即可。给定 $\mathcal K$ 后，$\xi$ 是独立副本贡献之和，单项为 $O(1/t)$，条件协变差为 (2) 末行被积式对 $N/(4t^2)$ 的积分。用特征函数的二次展开，三阶总余项由 $O(N(1)/t^3)$ 控制，故极限高斯噪声与任意随 $\mathcal K$ 抽取的联合聚点独立。

对任意固定的 $m$，$B_h(m)$ 联合收敛到中心高斯场，协方差为 $G_{hl}/2$，并与所保留的 $y$ 的有界函数独立。这是[整函数极限 (2)](coherent.md#随机整函数的极限)和[条件特征函数 (1)](dynamics.md#条件极限)的直接应用。确实对 $y$ 的有界测试，$\mathcal U_m e^{2A_h}$ 的条件均值就是 $\langle e^{2A_h}\mid y\rangle_t$。其自身二阶范数为一，联合极限是 $\exp(2B_h(m)-2G_{hh})$，故用任意倍数的 $h$ 即可识别联合矩母函数。这里固定偏置的基本二阶矩由等距性给出。

沿任意共同聚点把 (1) 中独立的 $\xi$ 去掉。对每个 $m,h$，剩余的
$$
             Z_h^*+K(mPh)
$$
是与 $y$ 的所留读数独立的中心高斯，方差为
$$
        \tfrac12\left(G_{hh}-\|Ph\|_{L^2(\nu)}^2
                                      +\|mPh\|_{L^2(\nu)}^2\right).
                                                                    \tag{7}
$$
取 $m=0$ 就给 $Z^*$，且其二阶矩收敛也由 (1) 和给定 $\mathcal K$ 后的正交性得到。$P1=1$ 给 $Z_1^*=0$ 于极限。再以 $h=1$ 取各个 $m$，可用标量放大得到全部 $K$ 的高斯联合律。

最后，任取在 $\operatorname{supp} f$ 上严格正的 $h$ 及光滑 $v$。$(Ph)^{-1}$ 在支撑附近光滑有界，故可以取 $m=\lambda v/(Ph)$ 于充分小的正负 $\lambda$。由 (7) 得 $Z_h^*+\lambda K(v)$ 的高斯律，方差没有一次项。两个边缘都高斯，故与任意有界筛选相乘的联合矩母函数也处处解析，等式可延拓到全部 $\lambda$。这给 $Z_h^*,K(v)$ 和所留的 $y$ 的读数的联合独立。对一般带号 $h$ 加足够大的常数，因极限 $Z_1^*=0$ 即得同样结论。对三组测试分别取线性组合即可。联合抽取只需预先取可数稠密的参数值，其余由连续性延拓。
