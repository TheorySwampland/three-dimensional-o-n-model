# 几何分层的整盒预测与单色分位数

**研究推导，待复核。** 三维最近邻 XY 在 $\beta_\chi$。记号沿用[分位数](quantile.md)，使用[全尺度柱曲率 H](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)。以下把整层预测的量化代价从 $\exp(Cm^2)$ 降到 $\exp(Cm^2/\log^2(R/r))$ 乘一个多项式，付出任意小的距离幂损失。对空间立方群平均为零的部分也适用。

## 可增长的预测阶数

给定 $Q_R$ 以外的全部自旋 $Y$，记 $\mu_Y$ 为 $Q_r$ 真角的条件律，$\mu$ 为原边缘，$\mathcal A$ 为空间立方群平均。取 $M=R/r\ge 8$，$\lambda=\alpha>1/2$ 或 $\lambda=3/2$，分别记
$$
      W=\|\mu_Y-\mu\|_{\rm TV},\qquad
      W=\|\mu_Y-\mathcal A\mu_Y\|_{\rm TV}.
$$
这里 $\alpha$ 取[全部固定阶的预测 (1)](../../../ising-to-o-n/work/xy-cft/entropy/tower.md)。固定 $0<\epsilon<1/2$，在普通全格自由态 $\pi$ 下，对任意整数 $2\le m\le c_\epsilon r M^{1-\epsilon}$ 有
$$
       \boxed{\quad
       \|W\|_m
          \le C_\epsilon m^{C}
             \exp\left\{\frac{C_\epsilon m^2}{\log^2 M}\right\}
                         M^{-(1-\epsilon)\lambda}.
       \quad}                                                     \tag{1}
$$
特别地，任给 $0<\zeta<\lambda$，有
$$
       \pi\big\{W\ge M^{-\lambda+\zeta}\big\}
                    \le C_\zeta\exp\{-c_\zeta(\log M)^{5/2}\}.      \tag{2}
$$
先选 $\epsilon\lambda<\zeta/4$，再用 $m=\lfloor c_1(\log M)^{3/2}\rfloor$，取 $c_1$ 足够小，Markov 即得。$M$ 有界时可增大常数。

## 同一批内盒和对数半径

只须考虑 $M$ 充分大。取 $R_0=\lfloor r M^{1-\epsilon}/4\rfloor$，在 $Q_{\lfloor R_0/500\rfloor}$ 以步长 $8(1+r)$ 选 $N\asymp (R_0/r)^3$ 个中心。置
$$
            B=(R_0/r)^{3/2-\lambda}.
$$
完整立方表 $Z_j$ 的半径取
$$
           L_j=\left\lfloor R_0
                    \big(R/(2R_0)\big)^{j/m}\right\rfloor,
                        \qquad 0\le j\le m .
$$
在第 $j$ 层内外分别留宽 $cL_j\min(1,\epsilon\log M/m)$ 放两道平行切口，$c>0$ 充分小。截口取整后仍有同阶余量，且相邻两层的截口互离。用 $p_j$ 记层边缘，$v_j,u_j$ 为只删内、外切口后相对于 $p_j$ 的密度。对任一所选中心，取其半径 $r$ 小盒，给出 $Z_j=z$ 后以上述相应方式计算全变差 $a_{j,i}(z)$。则
$$
 \begin{gathered}
   \int u_j v_j\,dp_j\le K,\qquad u_j,v_j\ge1/K,\qquad
                  \int u_j\,dp_j=\int v_j\,dp_j=1,\\
   \frac{dP(Z_j\in\cdot\mid Z_{j+1}=w)}{dp_j}(z)
                                   \le K u_j(z)v_{j+1}(w),\\
              \sum_i a_{j,i}(z)^2\le C B^2\log(e K v_j(z)),
       \qquad K=\exp\big(C_\epsilon(1+m^2/\log^2 M)\big).           \tag{3}
 \end{gathered}
$$
具体沿用[两种权及共同预算](../../../ising-to-o-n/work/xy-cft/entropy/tower.md#密度的两种权)。每张切口只需分为 $O_\epsilon(1+m^2/\log^2 M)$ 片，片径小于邻近余量的一成。两张切口相隔时允许尺度不同，删边上界分别对各片使用 H 后相加，两道归一删边权的积仍有[分离比较 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#反向比较的方向)。若相邻半径相差很大，两切口相距至少较大半径的固定倍数，故同一分片数有效。

对第三行，中心小盒群共用半径 $R_0/4$ 的自由参考。该切口到每张 $Z_j$ 的内切口有 $L_j$ 阶余量。在给定 $Z_j$ 以后，小盒群联合律被这份自由边缘乘 $K v_j(z)$ 支配，只用[正向删边](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)。该自由参考上，任取各中心模至多一的测试，按对应方式减全格均值或立方群均值，有系数平方和至多一的加权和除以 $B$ 的共同亚高斯界，见[局部权和](../../../ising-to-o-n/work/xy-cft/smoothing/weight.md#结论)和[二阶估计](../../../ising-to-o-n/work/xy-cft/entropy/entire.md#局部读数可以随地点改变)。用指数 Jensen，再逐 $z$ 取测试及系数的上确界，即得 (3)。内盒群与 $B$ 自始至终不随层号改变。

## 一次传递

在第 $b$ 步用 $a_{b,i}\le c_i v_b^{1/b}$ 和 $\sum_i c_i^2\le D_b B^2$。和[固定半径段](quantile.md#将预测阶数增加到对数的平方根)相同，$D_1\le C K^2\log(eK^2)$。取 $h=b+1$，令 $a_i=a_{b,i}$。直接对 $i$ 用 Hölder 得
$$
 \begin{aligned}
 \sum_i\left(\int u_b a_i^h \,dp_b\right)^{2/h}
 &\le \left(\sum_i c_i^2\right)^{1-2/h}
        \left(\int u_b v_b^{1-1/b}\sum_i a_i^2\,dp_b\right)^{2/h}\\
 &\le B^2 D_b^{1-2/h}(C b K^2)^{2/h}.
 \end{aligned}
$$
$h=2$ 时略去第一因子。末步用 $x^{-1/b}\log(e x)\le C b$ 于 $x=K v_b\ge1$。因此不用逐个对数档取范数再求和。用 (3) 第二行及条件 Jensen，可取
$$
                  D_h= D_{h-1}^{1-2/h}(C h K^3)^{2/h}.
$$
故 $D_m\le C m K^3$。末层对 $v_m$ 积分得 $\sum_i\|a_{m,i}\|_m^2\le D_m B^2$。每个中心处的半径 $R$ 盒外部均被 $Z_m$ 与小盒隔开，用 Markov 性和条件 Jensen，再取中心中的最小值，就有 $\|W\|_m\le D_m^{1/2} B/\sqrt N$。这证明 (1)。

## 对任意 Gibbs 态的要求

若 $\eta\ne\pi$，则[分位数 (9)](quantile.md#将预测阶数增加到对数的平方根)提高为
$$
  \boxed{\quad
      d(R)\gtrsim_\eta(\log R)^{5/2},\qquad
      \log M_l(s)\gtrsim_{\eta,s}(\log l)^{5/2},\qquad
      b_L(\theta)\gtrsim_{\eta,\theta}(\log L)^{5/6}.
       \quad}                                                      \tag{4}
$$
其中 $s>0$、$0<\theta<1/3$ 固定，$M_l(s)=\pi(e^{s j_l})$。第一式取两态有固定差异的一个固定内盒事件，在 $\eta$ 下其外壁预测有正概率偏离，以 (2) 和二值熵即可。再用[单尺度 (1)](quantile.md#单尺度结论)取 $R=\lceil Cl/\min(s,1)\rceil$。末式若失败，在[分位数递推 (8)](quantile.md#可以排除只有很早的尺度贡献分位数)中用 $b=b_L(\theta)=o((\log L)^{5/6})$ 的子列，所得 $\log M_L(1)=O(b^3)$ 与第二式矛盾。仍未排除上述增长。

## 回到给定任意外角

取 $R\ge8r$，$S_R=\partial Q_R$，$\nu_y$ 是在 $S_R$ 给出任一角表 $y$ 后 $Q_r$ 的边缘。对每个 $0<\epsilon<1/2$，
$$
 \boxed{\quad
       \sup_y\|\nu_y-\mu\|_{\rm TV}
          \le C_\epsilon M^{-(1-\epsilon)\alpha}
                    \exp\left(C_\epsilon b_R^2/(\log M)^{2/3}\right).
       \quad}                                                      \tag{5}
$$
从 [跨环式 (4)](annulus.md#增加整层预测的阶数) 的 Hölder 证明出发，取 $v=\lfloor R/2\rfloor$，则在 $S_v$ 给出 $S_R=y$ 后的密度相对于真实边缘的 $m/(m-1)$ 范数至多为 $\exp(Cb_R^3/m)$。取 (1) 中的距离损失为 $\epsilon/2$，另取 $m=\max(2,\lceil b_R(\log M)^{2/3}\rceil)$。若 $b_R\ge(\log M)^{5/6}$，放大 $C_\epsilon$ 后直接用一。否则 $m\le 2+(\log M)^{3/2}$，在 $M$ 充分大时允许，多项式损失由剩余的 $\epsilon/2$ 吸收。余下有界 $M$ 仍用一。

以 $\alpha$ 改成 $3/2$，左边改成 $\sup_y\|\nu_y-\mathcal A\nu_y\|_{\rm TV}$，有同样估计。若再要求内壁也逐点给定，按[固定内盒的密度比较](annulus.md#增加整层预测的阶数)的末步，$K_{r,R}-1$ 的绝对值上界可用 (5) 的右侧再乘 $C e^{C r^2}$。这些结论仍显式依赖 $b_R$。
