# 任意半径的自由子图与有质量上界

记 $L$ 是三维正格点 Laplace 算子，$A=6I-L$，$G_0=(L^{-1})_{00}$。取任一有限格点域 $D$，每点的自旋维数为 $d\ge4$，写
$$
       v_i=\sqrt{t_i}\,s_i,\qquad s_i\in S^{d-1},\quad 0<t_i\le1 .
$$
在各点独立球面概率下，以 $\exp(\beta\sum_{i\sim j}v_i\cdot v_j)$ 加权，求和只过域内无向边一次。设 $b=\beta/d$，$G_{ij}=\langle v_i\cdot v_j\rangle$。本页的 $G$ 有对角 $t_i$，$G_0$ 始终是标准格林常数。以下为研究推导，待复核。

## 一　带半径的矩阵方程

在 $D$ 上写
$$
  M=\operatorname{diag}\left(\frac{1+b\sum_{k\sim i}G_{ik}}{t_i}\right)-b A_D,
         \qquad T=\operatorname{diag}(t_i).
$$
其中 $A_D$ 只取内邻点。则有逐项不等式
$$
       \boxed{\quad MG=I+E,\qquad
                       0\le E\le \frac{2}{d}T^{-1}G .\quad}           \tag{1}
$$
这是[定点角响应](../phase-diagram/window.md#固定原点)的非均匀版本，实际边权为 $\beta\sqrt{t_i t_j}$。

确实，固定 $s_i=e_1$，把 $i$ 删去，给邻点 $k$ 加场 $\beta\sqrt{t_i t_k}\,e_1$。令 $H_{jk},K_{jk}$ 是余图中单位自旋的第一坐标及第二坐标协方差。取 $j\ne i$。由共同旋转与[钉点式 (2)](../dimer-hit/pin.md#单点条件均值和剩余项)，
$$
 \begin{aligned}
  G_{ij}&=\beta\,t_i\sum_{k\sim i}\sqrt{t_j t_k}\, K_{jk},\\
  G_{jk}&=\frac{G_{ij}G_{ik}}{t_i}
                  +\sqrt{t_j t_k}\,[H_{jk}+(d-1)K_{jk}],
                       \qquad |H_{jk}|\le K_{jk}.
 \end{aligned}
$$
第一行用无穷小旋转对 $s_j^2$ 分部积分，其中上标表示第二坐标。于是
$E_{ij}=b\sum_{k\sim i}\sqrt{t_jt_k}(K_{jk}-H_{jk})$，对角项为零，给出 (1)。$G$ 本身逐项非负，例如对边权作坐标级数展开。

由于 $G\mathbf1$ 逐项严格正，$MG\mathbf1\ge\mathbf1$，对 $M$ 作以 $G\mathbf1$ 为对角的左右缩放给严格对角占优。故 $M$ 正定、$K=M^{-1}$ 逐项非负。由 (1)，$K\le G$ 逐项成立，特别 $K_{ii}\le1$。

## 二　全格比较

令 $0\le b<G_0$，记
$$
  R=(bL+a)^{-1},\qquad R_{00}=1,\qquad \tau=6b+a .
$$
$a>0$ 由归一化唯一确定。$b=0$ 时 $a=1$。由[对角与增边单调性](many-component.md#一一个固定对角的比较)，$K\le R$ 逐项成立。令 $D_M$ 为 $M$ 的对角部分，则 $T^{-1}\le D_M$，并且
$$
      K T^{-1}\le K D_M= I+b K A_D
                       \le I+b R A=\tau R .
$$
最后一步将有限矩阵嵌入全格，所有比较均逐项。由此 (1) 给出 $G\le R+(2\tau/d)R G$。若 $a>2\tau/d$，因 $R$ 行和为 $1/a$，迭代得
$$
     \boxed{\qquad
        0\le G_{ij}\le \big(bL+a-2\tau/d\big)^{-1}_{ij} .
          \qquad}                                                    \tag{2}
$$
此处有限矩阵在外部补零，故扩大中间求和无害。

令 $0<\delta\le G_0$，$0\le b\le G_0-\delta$。有 $a\ge c\delta^2$，$\tau\le C$。事实上 $b$ 离 $G_0$ 固定距离时由单调性即可；在 $b\ge G_0/2$ 时
$$
    G_0-b=\int\frac{a/b}{\lambda(k)(\lambda(k)+a/b)}\,dk\le C\sqrt a ,
$$
其中 $\lambda$ 是 $L$ 的符号。因而只需 $d\ge C_0\delta^{-2}$，(2) 中的质量平方就至少为 $c\delta^2$。常数都不依赖 $D$ 或 $t$。

## 三　一个面与样本矩阵

仍用上节 $\delta,d$ 的条件。由 (2) 可得
$$
  \|G\|_{\rm op}\le C\delta^{-2},\qquad
  \|G|_S\|_{\rm op}\le C\delta^{-1}
   \quad\text{若 }S\text{ 含于至多六张坐标面之并}.                         \tag{3}
$$
第一式直接按行求和。对单张面，在 (2) 右端按该面求和得到一维格林核，于任一点的值至多
$\int_{-\pi}^{\pi}(2b(1-\cos p)+a-2\tau/d)^{-1}dp/(2\pi)\le C/\delta$。这里 $b<G_0/2$ 时用质量的绝对正下界，其余用 $1-\cos p\gtrsim p^2$。对六张面求和即可。$S$ 上的测试允许任意符号。

令 $Q_{ij}=v_i\cdot v_j$ 为样本 Gram 矩阵。若 $n=|D|\le d$，则
$$
     \Pr(\|Q\|_{\rm op}>C\delta^{-2})\le e^{-cd}.
 \tag{4}
$$
事实上，写 $V$ 为以 $v_i^{\mathsf T}$ 为各行的矩阵。任意单位向量 $z\in\mathbb R^n$ 和 $w\in\mathbb R^d$，用[半圆插值 (1)](../ising-ii/semicircle.md)的零背景单轴情形，得
$$
 \log\mathbb E e^{s z^{\mathsf T}Vw}
 \le \frac{s^2}{2d}|z|^{\mathsf T}G|z|
 \le C s^2/(d\delta^2).
$$
$|z|$ 是逐项绝对值。两个单位球面各取一个 $1/4$ 网，基数相乘至多 $9^{n+d}$。矩阵范数至多是网点最大双线性读数绝对值的两倍，逐点用上述高斯尾估计并取充分大的常数即得 (4)。

## 四　与外自旋的关系

取 $N$ 分量的盒内律，给定盒外任意确定自旋。再给定盒内所有自旋在某个固定子空间上的投影，要求该空间包含所有外邻自旋。若空间维数为 $k$，剩余的 $d=N-k$ 维自旋是本页的模型，$t_i$ 是投影后剩余的平方长度，几乎处处严格正。因而 (3)、(4) 可以对投影作任意平均。此处需要检查的是 $\beta/(N-k)$ 与 $G_0$ 的间隙，不能只使用投影以前的比值。
