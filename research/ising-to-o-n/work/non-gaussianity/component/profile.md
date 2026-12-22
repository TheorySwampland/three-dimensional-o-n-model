# 热核估计在连续取行时的位置界

**研究推导，待复核。** 续[局部热核测试](local.md)及[一点源的系数](contact.md#计算一点源的系数)。为了在一次对角测试以后把结果当作另一次测试的误差，需要保留**随测试中心移动**的点态上界。记 $L=b_0\mathcal L,\ p_t=e^{-t L}$，$M_l$ 用最大范数盒。大参数 $A\ge2$，热核测试半径 $1\le H\le A$。下文 $\lesssim_*$ 允许固定次的 $\log(2A)$。记
$$
              D_l(z)=l^{-3}(1+|z|/l)^{-4},\qquad
       \mathcal T_H^a u=\sum_{1\le l\le2H,\ l\ {\rm 二进}}
                                l^a D_l*|u|.
$$

## 在另一个中心读出

若行误差对 $\sigma(v)\le1,\ \|v\|_1\le\sqrt A$ 的有限实窗满足
$$
                 |E(i,v)|\le e_i+h_i\|v\|_1,
$$
则用[有限时间对角算子](contact.md#计算一点源的系数)有
$$
       |\mathcal D_H(E)|\lesssim
                     \mathcal T_H^{1/2} e+\mathcal T_H^1 h.          \tag{1}
$$
确实在 $l\le\sqrt{1+t}<2l$ 上，$J_t(y)=\sum_i p_t^y(i) E(i,p_t^y)$ 的 $j\le2$ 阶差分逐点至多
$$
    C l^{-j}\sum_i l^{-3}(1+|y-i|/l)^{-8}(e_i/\sqrt l+h_i).
$$
热核差分归一及有限截断按[原估计](local.md)。卷积 $P_H$ 时在半径 $l$ 内用中心二阶差，系数总费用至多 $C/l$，上式空间核只需平移 $O(l)$。零频项同样满足此界。半径 $l$ 外用 $|P_H(z)|\lesssim(1+|z|)^{-4}$，按卷积的两段至少一段距离不小于总距离一半得到核上界 $C D_l/l$。乘时间长度 $4l^2$ 并求和即得 (1)。

以下用 $[s]$ 代指一份非负位置上界 $b$ 满足 $M_l(b)\lesssim_* l^{-s}$ 于 $1\le l\le A^4$。位置上界可以依赖已经固定的点窗，每次出现可以不同。若要在以后才选择新点窗，则写作 $[s]_{\rm old}$ 的上界只许用旧点窗，且对所有新点窗**同时成立**。$s=0$ 可直接取常数。只用 $0\le s<3$。有
$$
     \mathcal T_H^a [s]\ \lesssim_*
          H^{(a-s)_+}[(s-a)_+],\qquad a=1/2,1.                    \tag{2}
$$
确实在半径 $r$ 取平均，$D_l*b$ 的平均至多为 $C\min(M_r(b),M_l(b))$，分别用卷积的一次范数及按 $l$ 盒覆盖。分 $l<r,l\ge r$ 求和即可。写上式时，符号右侧可直接取归一化后的左侧。

同理若 $A^2\ge H^2$，用正热核只加热行指标时，一份 $[s]$ 源在时间 $[0,H^2]$ 内的积分至多付 $O_*(H^{(2-s)_+})$，一阶差分至多付 $O_*(H^{(1-s)_+})$。若还要乘 $|(K v)_i|$，可直接用常数界。对一致源 $[0]$ 则可按[单行估计 (3)](window.md#只加热一行)分别把指数换为 $3/2,1/2$。

## 原二点的误差

设 $U$ 对称、对角为零，在两份 $\sigma$ 上有界 $B$，满足
$$
             L_i U_{ij}=c\{-\theta_i g_{ij}+z_i K_{ij}+E_{ij}\},
                  \qquad c\asymp1,\qquad \|g-K\|_\infty\lesssim\rho .
$$
若 $\rho A=o(1)$，则
$$
       \theta=z+\mathcal D_H(E)+O(B H^{-2})
                       -\mathcal D_H\big(\theta_i(g-K)_{ij}\big).    \tag{3}
$$
这是[原对角恒等式](diagonal.md#代入两行磁范数)，将终值项除以 $c$ 即可。若忽略最后一项时的总上界为几份 $C_s[s]$ 的和，取绝对值用 (1) 后按 $C\rho\mathcal T_H^1$ 迭代，仍有同样类型的上界。确实该正线性算子是若干卷积的和，核一次范数为 $O(\rho H)$，故在每个 $M_l$ 上都可求几何级数。对有界的 $\theta$，迭代余项趋零。尤其 (3) 末项**本身**可另按
$$
        \sum_s C_s\, O_*\left(\rho H^{(1-s)_+}\right)[(s-1)_+]        \tag{4}
$$
估计，此次使用 (2)。这些叙述也对同一位置界下的多组方程一致成立。

## 一枚点窗

对点窗对 $(x,u)$，$\sigma(u)\le1$，记
$$
        \omega_i^{xu}=\mathbf1_{i=x}+|u_i|,\qquad
        Z_i^{xu}=|z_i^{xu}| .
$$
则
$$
                       \omega^{xu}+Z^{xu}\ \lesssim_*[5/2].         \tag{5}
$$
$\omega$ 见[局部平均](local.md)。对 $Z$，只需估 $P*((K\mathbf1_x)(K u))$。置 $F=(K\mathbf1_x)(K u)$。由[两因子均方根 (4)](contact.md#计算一点源的系数)有 $M_l(|F|)\lesssim l^{-3/2}$。还有
$$
                        M_l(|\nabla F|)\lesssim l^{-5/2}\log(2l).
$$
在半径 $l$ 的盒 $D$ 中
$$
  \sum_{i\in D} (1+|i-x|)^{-2}(1+|i-y|)^{-1}
                       \lesssim \log(2l),
$$
将两因子按大小重排至同心即可，或按两距离较小者分壳。交换 $1,2$ 亦可。$y$ 在加倍盒内时乘 $|u_y|$ 求和至多付 $C\sqrt l$。在到盒心距离 $r\ge2l$ 的二进壳上，$y$ 的幂次为一时费用至多 $C\sqrt r\, l/r$，幂次为二时至多 $C\sqrt r\, l^2/r^2$。求和除以盒体积即得差分估计。这里使用了 $|\nabla K(i)|\lesssim(1+|i|)^{-2}$。

由此得到 $M_l(Z^{xu})\lesssim l^{-5/2}\log^2(2l)$。确实 $\sum P=0$，长于 $l$ 的平移按 $M_l(|F|)$，其余按一阶望远镜差分，权重有截断一次矩 $O(\log(2l))$。这就够用。
## 在插入位置计算系数

设对称、对角为零的矩阵 $V$ 对所有许可窗 $u$ 和所有相邻 $y,y'$ 满足
$$
          |V(y,u)|\le M,\qquad |V(y,u)-V(y',u)|\le D.
$$
可假设 $D\ge M/A^4$。令
$$
 \begin{aligned}
     E_{ij}^{x,u}(V)
      &=\mathbf1_{i=x}
             [ V(j,u)-g_{ij} V(i,u)-g(i,u)V(i,j)]\\
      &\quad+u_i [V(j,x)-g_{ij}V(i,x)-g_{ix} V(i,j)]
                                         -z_i^{xu}V(i,j).
 \end{aligned}
$$
$g$ 用[单行界 (2)](radial.md#单行的任意固定次矩)，$d_0$ 见[原系数](contact.md)。有
$$
 \begin{aligned}
    |\mathcal D_H(E^{x,u}(V))(x)-d_0 V(x,u)|
             &\lesssim_* D+(\rho+H^{-2})M,\\
    |\mathcal D_H(E^{x,u}(V))|&\lesssim_* M [3/2].
 \end{aligned}                                                       \tag{6}
$$
第二式对所有输出位置，直接由 (1)、(2)、(5) 得到。含 $\omega$ 的源对 $v$ 可按 $C M\|v\|_1$ 计，末项同样成立。

为证第一式，减去 $\mathbf1_{i=x}(1-K_{ij})V(x,u)$，其费用按[一点源 (3)](contact.md#计算一点源的系数)计。含 $g-K$ 的误差乘 $\mathbf1_{i=x}$，只付 $C\rho M$。其余项的逐点上界为
$$
        C D \,(\omega_i^{xu}+ Z_i^{xu})
                         \min\{A^4,1+|i-x|+|i-j|\}.
$$
这里 $V(i,j)$ 可用到对角的差分。按 (1) 的逐段证明，在中心 $y$ 用两根热核，$j'$ 阶差分给出的界为
$$
        C D l^{-j'}l^{-5/2}\log^2(2l)
                    [l+\min\{A^4,|y-x|\}],\qquad j'\le2 .
$$
对 $P_H$ 在 $x$ 算卷积，短于 $l$ 的平移用二阶差分及零频项，长于 $l$ 的平移用核的绝对值。后者求和中
$\sum_{|z|>l}|P_H(z)|[l+\min(A^4,|z|)]\lesssim\log(2A)$。
故再乘时间长度以后逐段至多付 $O_*(D l^{-1/2})$，证完 (6)。
