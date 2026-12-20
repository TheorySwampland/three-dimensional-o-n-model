# 任意两臂的层次块与增广有符号比较

## 定理

取 $N=d+1\ge3$。固定两个端点 $p,q$，在其间放任意有限零场球面铁磁网络。另加若干互不相交的[层次块](hierarchy.md#构造与结论)，第 $i$ 块的指定窗口为 $U_i$，与外部的全部作用为
$$
                   (a_i s_p+b_i s_q)\cdot S_{U_i},\qquad a_i,b_i\ge0.
$$
各块内部强度及两臂系数都可不同。对每个块内取任意实测试列 $V_i$，另取 $v_p,v_q\in\mathbb R$。记
$$
 S=v_p s_p+v_q s_q+\sum_i S_{V_i},\quad
 t=s_p\cdot s_q,\quad g=\mathbb E t,\quad
 V_\pm=(s_p\pm s_q)/\sqrt2 .
$$
则
$$
 \boxed{\quad
     \operatorname{Cov}(t,|S|^2)
       \le\frac{1-g}{N+g}(\mathbb E S\cdot V_+)^2
              -\frac{1+g}{N-g}(\mathbb E S\cdot V_-)^2 .
     \quad}                                                          \tag{1}
$$

这给出[增广矩阵](cycle-matrix.md#端点修正)的有符号比较。初始两端网络的内部点不放测试系数。两臂相等时可另见[纯角度证明](balanced-block.md)。这里同时去掉两臂相等和[仅测试块的指定窗口](hierarchy.md#以整块为中间读数)的限制。证明中所需的块内条件就是[逐极点方差下界](pole-energy.md#结论)及其前面的展开，因而同一结论还适用于满足该条件的其他块。

## 条件均值的极点

先假定每个块由有限步构造，各 $U_i$ 坐标及 $a_i,b_i$ 皆严格正，且至少有一块。记 $x=1+t,\ m=1+g,\ n=1-g$，$\nu$ 为实际角律，$\rho_+=x\nu/m,\ \rho_-=(2-x)\nu/n$。取
$$
   C(f)=-\operatorname{Cov}_\nu(x,f),\qquad
   c_\pm(f)=-\operatorname{Cov}_{\rho_\pm}(x,f).
$$
用 $M_+=mD,\ M_-=-n\tilde D$ 表示[角权拆分](slope.md)的两个通道。

令 $r_i=(a_i-b_i)^2/(2a_i b_i)$。给定端点后，第 $i$ 块的平方场变量为 $z=a_i b_i(x+r_i)$。记块配分在 $z$ 中的根为 $-\xi_{ij}$，在 $x$ 中为 $-R_{ij}$，置
$$
    R_{ij}=r_i+\xi_{ij}/(a_i b_i),\qquad
    u_{ij}=\frac1{x+R_{ij}},\qquad
    A_{ij}=\frac{a_{ij}(V_i)}{\sqrt{a_i b_i}} ,
$$
其中 $a_{ij}(V_i)$ 为[残数展开 (1)](pole-energy.md#结论)中的残数。该块的角权对数导数为 $h_i=\sum_j u_{ij}$。设所有块内测试之和的条件均值为 $\phi_+ V_++\phi_- V_-$，第 $i$ 块的条件方差迹为 $L_i$。则
$$
 \begin{aligned}
      \phi_+&=\sum_{i,j}\sqrt{r_i+2}\,A_{ij}u_{ij},\\
      \phi_-&=\sum_{i,j}\operatorname{sgn}(a_i-b_i)\sqrt{r_i}\,
                                           A_{ij}u_{ij},\\
       -L_i'&\ge d\sum_j A_{ij}^2 u_{ij}^2 .
 \end{aligned}                                                       \tag{2}
$$
最后一式来自对 $x$ 求导，产生因子 $a_i b_i$。因而
$$
                  C(L_i)\ge d\sum_j A_{ij}^2 C(u_{ij}).                \tag{3}
$$
按[条件方差公式 (3)](balance.md#条件方差的一般准则)，块间在给定两端下独立，将 (1) 的两端系数消去后，只需
$$
            M_+(\phi_+,\phi_+)+M_-(\phi_-,\phi_-)
                            \le\sum_i C(L_i) .                          \tag{4}
$$

## 分组重权与逐根测试

设 $F_{i,+}=(2-x)h_i,\ F_{i,-}=-x h_i$，并令 $F_\pm$ 是所有块连同初始两端网络的相应总和。置
$$
             b_{i,+}=\frac{c_+(h_i)}{c_+(F_{i,+})},\qquad
             b_{i,-}=\frac{c_-(h_i)}{c_-(F_{i,-})}.
$$
各分母严格正，因两个通道中的单根函数分别是 $(2+R)u_R-1$ 与 $R u_R-1$，其中 $u_R=1/(x+R)$。由[向左移动质量的比较 (1)](transport.md#结论)，有
$$
 \begin{aligned}
  M_+(\phi_+,\phi_+)
      &\le\sum_{i,j}(r_i+2)b_{i,+} A_{ij}^2 M_+(u_{ij},F_+),\\
  M_-(\phi_-,\phi_-)
      &\le\sum_{i,j} r_i b_{i,-} A_{ij}^2 M_-(u_{ij},F_-).
 \end{aligned}                                                       \tag{5}
$$

具体地，在有限根乘积上，原概率在第 $i,j$ 个根的权重正比于
$(2+R_{ij})c_+(u_{ij})$ 或 $R_{ij}c_-(u_{ij})$。组内分别乘
$$
              \frac1{(2+R_{ij})b_{i,+}},\qquad
              \frac1{R_{ij} b_{i,-}} .
$$
两种乘数均随根参数不增，组内总质量不变，满足所引比较所需的随机次序。其测试数分别取
$$
       \sqrt{r_i+2}\,b_{i,+} A_{ij},\qquad
       \operatorname{sgn}(a_i-b_i)\sqrt{r_i}\, b_{i,-} A_{ij}.
$$
在初始网络各根上不动质量，测试数为零。乘回原总质量的平方及各通道的因子 $m,n$ 即得 (5)。这里仅重权乘数要求非负、按根参数不增，测试数本身允许逐根变化和任意符号。

各块取有限部分乘积，初始两端网络用[角权的实根逼近](shift.md#外端角权)，以所得总角权计算各个量。两个通道的常数方向满足所需严格符号，对充分靠后的近似由极限处的严格性保证。各块的残数一致有界，$\sum_j R_{ij}^{-1}<\infty$，总角权对数导数在实区间上一致收敛。因此 (5) 以绝对收敛的和通过极限。

## 单根的角度代价

记 $W_0=x(2-x)$，对每个 $R>0$ 置
$$
             P_R=\frac{C(W_0 u_R')}{C(u_R)} .
$$
由[总导数公式](slope.md#总导数的恒等式)及[差通道公式](slope.md#差通道的拆分)，
$$
     M_+(u_R,F_+)=C(u_R)(d+P_R),\qquad
     M_-(u_R,F_-)=C(u_R)(d-P_R).
$$
且 $-d<P_R\le0$。上界因为以 $W_0$ 重权不增大 $x$ 的均值，再按递减的 $u_R^2$ 重权仍然如此，见[单点与角度](star-bundle.md#单点与角度)。下界因为 $d u_R+W_0 u_R'$ 严格递减，乘以 $2+R$ 后与
$(d-2)(2-x)u_R+R(2-x)^2u_R^2$ 只差常数。

反之，两个 $b_{i,\pm}$ 仍用整块的 $h_i$ 控制。确实，$-h_i'$ 递减，$-(x+r_i)^2 h_i'$ 不减，且
$$
                   h_i/(-h_i')>2(x+r_i),
$$
最后一式正是块沿指定方向的纵向方差严格正。故由[两个差商与区间反演](star-bundle.md#两个差商的乘积)，
$$
               (r_i+2)b_{i,+}+r_i b_{i,-}<1,\qquad 2 r_i b_{i,-}<1 .
$$
该证明中的 $l$ 与 $h_i$ 仅差常数倍，比例不变。这两个严格上界分别控制 $P=0$ 和 $P=-d$，线性插值即给出
$$
     (r_i+2)b_{i,+}(d+P)+r_i b_{i,-}(d-P)<d
                                \qquad (-d\le P\le0).
$$
将 $P=P_{R_{ij}}$ 逐根代入 (5)，再用 (3) 即得 (4)。这一做法把依赖整块的两个比值与依赖单根的导数项分开，故不用不同残数之间的相消。

有限步构造的结论由此成立。固定顶点数下的有限极限及零臂情形由原不等式连续得到。没有内块时直接用[端点的两个标量符号](slope.md#差通道的拆分)，两端完全不连通则由独立性或正强度趋零处理。
