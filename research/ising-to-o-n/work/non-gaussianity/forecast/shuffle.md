# 在三次余项处从旧端点读追加费用

**研究推导，待复核。** 取[修正后的独立桥](profile.md#修正后的独立桥)的三维最近邻零场、任意固定有限 $N\ge3$、偶周期磁化率端点同温周期极限、W、可积二荷纪录及全部记号。旧表 $I$ 由 $m$ 条共表桥按指定组打乱，留一根未用轴。现在保留一次端点和，给定这个和已经足以预测大次数追加引起的整张旧表换权。

## 结论

置 $\pi_i=v_i^2$，记
$$
     Q(i,j)=K_{ij}v_j/v_i,\qquad d_y(i)=(w_y)_i/v_i-1 .
$$
$Q$ 为关于 $\pi$ 可逆的概率转移阵，$\int d_y\,d\pi=0$。对
$$
      m\le s\le L D^{-2/3},\qquad
      \phi=(I_{\rm op}+Q)^{-1}(d_s-d_m)
$$
以 $\pi$ 作内积，定义
$$
 \begin{gathered}
       \mathcal I=2m\langle\phi,(I_{\rm op}+Q)\phi\rangle_\pi,\\
       A(I)=\sum_{i\in I}\phi(i)-2m\langle\phi,d_m\rangle_\pi,
                  \qquad F(I)=\exp\{A(I)-\mathcal I/2\}.
 \end{gathered}                                                      \tag{1}
$$
$I_{\rm op}$ 为恒等算子。和取全部 $2m$ 枚真实端点，不需知道配对或所在组。给定 $m$ 条完整旧路后记 $a$ 为余表，使用[指定追加与实场追加](loss.md#两种追加)的 $p_j^a,P_a(x)$。对两种追加分别置
$$
 \begin{array}{c|c|c}
        s & W_a & c(m,s)\\ \hline
        m+j,\ j\ge0\text{ 整数}&p_j^a&
                      p_{m+j}/p_m\\
        m+x,\ x\ge0&P_a(x)&
          \displaystyle\frac{P_0(s)}{P_0(m)}
                    e^{-m((1-a_s)^2-(1-a_m)^2)/2}.
 \end{array}
$$
则在归一旧路概率下，一致有
$$
        \boxed{\qquad
           \mathbb E\left|
                    \frac{\mathbb E[W_a\mid I]}{c(m,s)}-F(I)
                       \right|\longrightarrow0 .
           \qquad}                                                  \tag{2}
$$
第一行 $c(m,s)$ 可按[径向因子 (4)](profile.md#修正后的独立桥)替换。第二行指数只乘旧次数 $m$。还可用[追加费用的报告版](loss.md#证明)，即用未读轴主模的 $(M^b)^{2j}/(2j-1)!!$ 或 $e^{\sqrt{2x}M^b}$ 代替 $W_a$，条件改为旧表及其余未读轴的小精度整表报告 $(I,O)$，其中不报告轴 $b$。右边仍取同一 $F(I)$。

$\mathcal I$ 一致有界。沿其任一收敛子列，$A(I)$ 在原旧表律下趋于中心正态，在按追加权归一换权后的旧表律下趋于均值为 $\lim\mathcal I$ 的正态，两者的方差均为 $\lim\mathcal I$，允许为零。因此两份旧表律的总变差距离为
$$
       \boxed{\qquad
            2\Phi(\sqrt{\mathcal I}/2)-1+o(1),\qquad
       m\|w_s-w_m\|_2^2\le \mathcal I\le2m\|w_s-w_m\|_2^2 ,
         \qquad}                                                    \tag{3}
$$
$\Phi$ 为标准正态分布函数，总变差距离取两概率对事件之差的上确界。特别在上述范围内，给定旧表的相对追加费用趋于一当且仅当 $\sqrt m\|w_s-w_m\|_2\to0$。这一判据并未假设 $\mathcal I$ 有正下界。

## 先作逐端点的指数换权

记 $\epsilon=D^{1/3}$。原图单桥密度 $k(i,j)=K_{ij}/(v_i v_j)$ 相对 $\pi\otimes\pi$ 有正下界，平方积分有界。由[单腿响应 (5)](profile.md#主模的径向因子)，$\|d_y\|_\infty\lesssim\epsilon$ 对 $0\le y\le L D^{-2/3}$ 成立。因 $k\ge c>0$，$Q$ 在零均值列上的上确界范数至多为 $1-c$，用交替几何级数得 $\|\phi\|_\infty\lesssim\epsilon$。$Q$ 的谱在 $[0,1]$，所以立即有 (3) 中的比较，也有 $\mathcal I\lesssim m\epsilon^2\lesssim1$。

修正的独立单桥密度为
$$
              r_y(i,j)=k(i,j)+d_y(i)+d_y(j)+d_y(i)d_y(j) .
$$
由 $r_m$ 出发，对一对端点用 $e^{\phi(i)+\phi(j)}$ 换权后归一，得密度 $\widetilde r$。记单桥归一量为 $Z_\phi$。按 $r_m$ 的边缘 $1+d_m$，两端和的一次矩恰为 $2\langle\phi,d_m\rangle_\pi$，二次矩为
$2\langle\phi,(I_{\rm op}+Q)\phi\rangle_\pi+O(\epsilon^3)$。因此
$$
          m\log Z_\phi
             =2m\langle\phi,d_m\rangle_\pi+\mathcal I/2+o(1),
$$
用 $m\epsilon^3=o(1)$。全部独立桥换权的归一密度比从打乱后表中即可读取，正是 $(1+o(1))F(I)$。

对 $\widetilde r$ 积掉一端，得相对 $\pi$ 的边缘
$$
            \widetilde a=1+d_m+(I_{\rm op}+Q)\phi
                                +O(\epsilon^2)
                         =1+d_s+O(\epsilon^2)
$$
逐项成立。令 $u=1+d_s-\widetilde a$，$\int u\,d\pi=0$。用
$r'=\widetilde r+u(i)+u(j)$
替代 $\widetilde r$，得到边缘恰为 $1+d_s$ 的对称概率密度，仍有固定正下界。两者的单份相对平方误差 $\iint (r'-\widetilde r)^2/\widetilde r\,d\pi\,d\pi$ 至多 $C\epsilon^4$，故在打乱前 $m$ 份乘积的总变差距离至多 $C\sqrt{\exp(Cm\epsilon^4)-1}=o(1)$。

## 边缘相同时打乱的连续性

$r'$ 与 $r_s$ 在 $\pi\otimes\pi$ 的二范数之差为 $O(\epsilon)$。改以其共同边缘 $\nu=(1+d_s)\pi$ 的乘积作参考，记相应二点密度作为 $L^2(\nu)$ 算子为 $T,T'$。二者常数本征值为一，在常数正交补上的限制 $U,U'$ 满足
$$
       \|U\|_{\rm op},\|U'\|_{\rm op}\le 1-c,\quad
       \|U\|_{\rm HS}+\|U'\|_{\rm HS}\lesssim1,\quad
                         \|U-U'\|_{\rm HS}=o(1).
$$
算子范数由对称性和密度的正下界，减去常数核 $c$ 后除以 $1-c$ 仍为可逆测度下的转移算子。

对任一组 $l$ 条桥，先把起点、终点各自打乱。在 $\nu^{\otimes 2l}$ 下，两个密度的内积由[对称张量幂](../harmonic/independent.md#打乱一份独立平面表)给出，恰为
$$
                [z^l](1-z)^{-1}
                  \exp\left(\sum_{k\ge1}
                            \frac{z^k}{k}\operatorname{tr}((U U')^k)
                      \right) .                                    \tag{4}
$$
其中迹取乘积的 $k$ 次幂。也可将两个均匀配对的相对置换按圈展开，一圈长 $k$ 付 $1+\operatorname{tr}((U U')^k)$，按圈数求和即得。不需两个算子可交换或各自半正定。

指数内级数在某固定 $|z|\le1+c'$ 上一致有界，两份 $U$ 任意改成 $U'$ 或反向改动，差一致趋零。事实上乘积的迹范数有界，乘积之差的迹范数趋零，算子范数有统一谱隙，用望远镜求和即可。故指数函数的 Taylor 系数差可按绝对值求和且总和趋零。由 (4) 两次自配对及交叉配对，对任意 $l$，两份打乱后密度的平方距离一致趋零。一列全部打乱可再遗忘起终点，有限个不交组按乘积合并。这证明以 $r_s$ 的打乱表律替换 $r'$ 不改总变差极限。

## 回到共表概率

令 $\Lambda_m,\Lambda_s$ 为实际旧表律及其按 $W_a$ 归一换权后的律。按[指定追加公式](loss.md#证明)和[修正后的平方密度 (3)](profile.md#修正后的独立桥)，相对 $\sigma=\pi^{\otimes 2m}$，它们的密度与 $G_{\mathbf m,m},G_{\mathbf m,s}$ 的平方距离均趋零，且 $\mathbb E W_a/c(m,s)\to1$。若同时保留上述报告，两份密度各再配同一 $H_r$，对 $\sigma\otimes\gamma$ 的平方误差仍趋零。这里两种追加在所报告的各轴上均无实场。

在 $\sigma$ 下，$\phi$ 零均值，逐项 $O(\epsilon)$，$m\epsilon^2$ 有界，故 $F$ 的每个固定正次或负次矩均有界。由 Cauchy 可以把上述平方逼近的原表密度乘 $F$ 并保一次误差趋零。前两节正给出 $\int |G_{\mathbf m,s}-F G_{\mathbf m,m}|d\sigma\to0$。于是 $\Lambda_s$ 与 $F\Lambda_m$ 的绝对质量差趋零，报告版也一样。写出换权的条件期望即得 (2)。

在 $G_{\mathbf m,m}$ 下，$A(I)$ 是独立单桥上的中心和，最大单项为 $O(\epsilon)$，总方差为 $\mathcal I+o(1)$。因此所述原表高斯极限直接由独立和给出，零方差时依二阶矩。由总变差比较，$\Lambda_m$ 有同样极限。$\Lambda_m$ 下 $F$ 的固定次矩仍有界，因其对 $\sigma$ 的密度有一致二范数。于是 (2) 给 $\Lambda_s$ 下的正态指数换权极限。最后由 $\tfrac12\int |F-1|d\Lambda_m$ 读出 (3)，同一论证也给条件相对费用趋于一的充要条件。

特别若 $s-m=o(D^{-2/3})$，[单腿导数界 (5)](profile.md#主模的径向因子)给 $\sqrt m\|w_s-w_m\|_2=o(1)$。若 $m$ 与 $s-m$ 均达 $D^{-2/3}$ 级，判据保留的是实场诱导的磁化方向变化，纵向幅度已由归一量扣去。
