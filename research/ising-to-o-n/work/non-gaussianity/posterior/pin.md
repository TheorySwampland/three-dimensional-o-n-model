# 任意固定强度的稀疏真实钉扎只给出线性预测

取[局部报告估计](local.md)的三维临界 XY 自由态和半径列。写 $X=X_R$。要求
$$
    X_s/X\le C_0(s/R)^{3/2}\quad(1\le s\le R),\qquad
    X/R^{3/2}\longrightarrow\infty ,
                                                                    \tag{1}
$$
且沿本列每个归一磁场子列极限均为高斯。第二项使 $R^3/X^2\to0$，在局部 Fourier 比较中用到。$Q$ 为固定有界长方体。每点 $i\in RQ$ 以概率 $p_i\le T/X$ 独立抽中，给出完整的真实自旋。抽签独立于格点态，$T<\infty$ 任意固定。记 $D_i$ 为抽中指示，$\mathcal P$ 表示全部 $D_i,D_i s_i$，$L_D$ 为到 $\{D_i s_i^k\}_{i,k}$ 的实线性张成空间的投影。线性系数**不依赖于抽中集合**。

## 结论

对实磁窗 $J=\sum_{i\in RQ}u_i\cdot s_i$，有
$$
   \boxed{\qquad
     \sup_{\sum_i |u_i|^2\le1/X,\ (p_i)}
       \|\mathbb E[J\mid\mathcal P]-L_D J\|_2^2\longrightarrow0 .
      \qquad}                                                      \tag{2}
$$
线性预测的方差恰等于给原自旋的两个实分量分别加独立高斯噪声、以精度 $2p_i/(1-p_i)$ 作线性预测时的方差。即使抽中后允许依赖实际集合重选最佳线性系数，平均改进也为 $o(1)$，由两种投影之间的夹逼即得。若只抽过去，所得预测平方范数至多为使用整个过去的自旋作线性预测的平方范数加 $o(1)$。

[有角误差的报告](angle.md)中可取任意固定正角误差。此处要处理真实角度，不能以逐点的精度极限直接替代。做法是比较**每次加入一枚真自旋的预测增益**和一组局部读数的高斯观测增益，在高次谐波上允许损失常数。

## 增广与插值

用[单点恒等式 (1)](local.md)的 $W_i=S_i^\circ$，即 $s_i$ 加上 $g_{i,k}$ 的实、虚部，$2\le k\le L$。取 $L=R$（非整数时向上取整）。$\|W_i\|$ 一致有界。令 $W=(W_i)_i$，$G_*=\operatorname{Cov}(W)$，则
$$
       \|G_*\|_{\rm op}=O(X),\qquad
       \|(G_*)_{\rm high}\|_{\rm op}=o(X),
$$
并且一次与高次块相互正交。允许目标变为 $J=u^{\mathsf T}W$，$\|u\|\le1/\sqrt X$。特别地 $\mathbb E J^2\le C$ 且 $\|J\|_\infty\le C\sqrt{R^3/X}$。

取 $a\in[0,1]$，同时给出以下资料。

* 每点独立以概率 $a p_i$ 揭示真自旋。
* 另在各点独立给出 $Y_i=\sqrt{b p_i}\,W_i+Z_i$，$b=B(1-a)$，$Z_i$ 为独立标准实高斯，$B$ 将取固定的大常数。

写 $f_u(a)$ 为最佳条件预测的平方范数，$l_u(a)$ 为仅用 $Y_i$ 和带指示自旋坐标线性预测的平方范数。记
$$
              \Delta(a)=\sup_{\|u\|\le X^{-1/2}}(f_u-l_u).
$$
由[局部报告 (2)](local.md)和[后验外插](prediction.md)，$\Delta(0)=o(1)$。下面的 $o(1)$ 一致于 $a,(p_i),u$，先固定 $B$。

记 $A=\bigoplus_i p_i I$，$A_1$ 为只保留一次谐波块的同一矩阵。按带指示自旋的均值与协方差，线性等效精度为
$$
      D=bA+2a A_1(I-a A_1)^{-1},\qquad
      H=(I+G_*D)^{-1}G_*,\qquad w=Hu.
$$
确实，给定自旋，揭示读数的均值为 $ap_i s_i$，其与线性信号正交的剩余量有无条件协方差 $ap_i(1-ap_i) I_2/2$，且不同点的剩余量不相关。于是
$$
 \begin{aligned}
       l_u'&\ge 2\|A_1^{1/2}w\|^2-B\|A^{1/2}w\|^2,\\
       \|A^{1/2}w\|^2&\le C_T,\qquad
                \|(A-A_1)^{1/2}w\|^2=o(1).                          \tag{3}
 \end{aligned}
$$
最后一项因 $H$ 仍按谐波分块且 $0\le H\le G_*$。记 $v=\operatorname{Cov}(W,J\mid\text{全部资料})$，$e=\mathbb E\|A^{1/2}(v-w)\|^2$，$j=\mathbb E\|A^{1/2}v\|^2$。同[稀疏插值 (4)](sparse.md)有
$$
      \big|j-\|A^{1/2}w\|^2-e\big|\le C_T\Delta(a).                  \tag{4}
$$
这是因为 $\mathbb E v-w$ 与 $Aw$ 的内积是两个非线性增益部分的负内积，目标分别是 $u,Aw$，而 $\|Aw\|\le C_T/\sqrt X$。

## 单点 Fourier 增益

逐个 $i$ 略去本站的揭示，保留全部高斯报告，所得资料为 $\mathcal E_i$。记
$$
 \bar J_i=\mathbb E[J\mid\mathcal E_i],\quad
 v_i^0=\operatorname{Cov}(W_i,J\mid\mathcal E_i),\quad
 b_{ik}=\mathbb E[(J-\bar J_i)z_i^k\mid\mathcal E_i].
$$
写 $p(\theta)$ 为给定 $\mathcal E_i$ 的本站角度相对于 Haar 概率的密度，$\varepsilon_i=\|p-1\|_\infty$。一次真实揭示的条件增益为
$$
      D_i^*=\int
       \frac{|p(\theta)(\mathbb E[J\mid\theta_i=\theta,\mathcal E_i]
                                      -\bar J_i)|^2}{p(\theta)}
                         \frac{d\theta}{2\pi}.
$$
分子中被取模的函数零次系数为零，其余 Fourier 系数即 $b_{ik}$ 及共轭。

给定除本站外全部自旋和 $\mathcal E_i$ 后，本站单点 Gibbs 密度还乘一份权。其对数（略去常数）为
$$
   \sum_{j:\,|j-i|_1\le1,\ j\in RQ}
     \left(\sqrt{bp_j}\,Y_j\cdot W_j-\tfrac12 b p_j\|W_j\|^2\right).
$$
其它揭示不再改变这个条件密度。取正数 $c_k$ 可和，控制 $W_j$ 的第 $k$ 块及其所有一次角导数，见[单点展开](local.md)。故上述对数及其一次导数上界可取为 $\mathcal E_i$ 可测的
$$
        \xi_i=C\sum_{j:\,|j-i|_1\le1,\ j\in RQ}
                   \left(bp_j+\sqrt{bp_j}\sum_k c_k|Y_{j,k}|\right).
$$
由真实高斯噪声的构造和 $\sum c_k<\infty$，
$$
         \Pr(\xi_i>1)\le C e^{-c_{B,T} X},\qquad
         \mathbb E[\xi_i^2 J^2]\le C_{B,T}\mathbb E[J^2]/X .
$$
直接把 $Y$ 放大到独立噪声长度加信号长度上界即可。对加权噪声长度和，可先对权归一后用平方及指数 Jensen。例外事件上 $D_i^*\le4\|J\|_\infty^2$，总费用可忽略。以下在好事件 $\xi_i\le1$ 上工作。

此时边缘密度 $p$ 有正下界且一阶导数有界，常数仅依赖 $\beta_\chi$。另有
$$
             \sup_i\mathbb E[\varepsilon_i\,;\ \xi_i\le1]\to0 .       \tag{5}
$$
确实，对每个固定非零 Fourier 次数，先增给固定邻域外的全部真自旋。距该邻域至少一步的外部高斯报告不再增加信息，余下固定多个高斯报告可按总变差每点 $O_{B,T}(1/\sqrt X)$ 换成独立噪声，邻域内的原揭示每点只以 $O(1/X)$ 的概率出现。让邻域扩大，由[尾平凡](../../ising-ii/mixing.md)与平移不变性，原条件 Fourier 系数的一阶绝对矩趋零。好事件的密度族一致有界、等度连续，所以有限 Fourier 逼近给 (5)。

按 Parseval，在好事件上
$$
             D_i^*\le 2(1+C_\beta\varepsilon_i)|b_{i1}|^2+
                              C_\beta\sum_{k\ge2}|b_{ik}|^2.          \tag{6}
$$
关键是对 $k\ge2$ 有
$$
 \sum_{k\ge2}\left|b_{ik}
       -\mathbb E[(J-\bar J_i)g_{i,k}\mid\mathcal E_i]\right|^2
    \le C_\beta\big(\xi_i^2\operatorname{Var}(J\mid\mathcal E_i)
                                   +\rho_i^2\big),\qquad
       \rho_i=C\sum_{|j-i|_1\le1}\|u_j\| .                           \tag{7}
$$
盒外系数延零。为证此式，再给定其它全部自旋，在本站角度变化下，$J-\bar J_i$ 与其单点条件均值的偏差至多 $\rho_i$。对条件均值乘 $z_i^k-g_{i,k}$ 的积分，按[单点恒等式 (1)](local.md)可将本站条件密度减去未加高斯权的单点 Gibbs 密度，两者之差的上确界至多 $C_\beta\xi_i$。对 $z_i^k$ 的部分用 Parseval，对 $g_{i,k}$ 的部分用上确界平方可和性。余下偏差部分同样用这两项估计，代价至多 $C_\beta\rho_i^2$。最后条件 Jensen 即得 (7)。

式 (7) 右侧按 $p_i$ 加权取期望求和，费用为
$$
                   O_{B,T}(R^3/X^2+1/X^2)=o(1).
$$
删去 $k>L$ 的局部读数再多付至多
$C_T(R^3/X)\sum_{k>L}\|g_{i,k}\|_\infty^2=o(1)$，因为 $L\ge R$。从而 (6) 可用 $v_i^0$ 的首次块和高次块分别控制，首次块保留精确系数二，后者仅需常数倍。

## 误差吸收

写 $v_i$ 为 $v$ 的本站块。全协方差公式给
$$
 \|\mathbb E[v_i\mid\mathcal E_i]-v_i^0\|
       \le C a p_i\sqrt{\operatorname{Var}(J\mid\mathcal E_i)} .
$$
确实仅以概率 $ap_i$ 新读本站，且 $\|W_i\|\le C$。因而
$$
 \sum_i p_i\mathbb E\|\mathbb E[v_i\mid\mathcal E_i]-v_i^0\|^2
                           \le C_T R^3/X^3=o(1).
$$
结合 Jensen 和平方和三角不等式即得
$$
 \sum_i p_i\mathbb E\|v_i^0\|^2\le(1+o(1))j+o(1),\qquad
 \sum_i p_i\mathbb E\|v_i^0-w_i\|^2\le2e+o(1).
$$
例如第一项令混合项系数为 $(R^3/X^3)^{1/2}$ 即可。对 (6) 中有 $\varepsilon_i$ 的项，将 $v_i^0$ 在 $w_i$ 处分开。确定部分由 (3)、(5) 为 $o(1)$，余下用好事件下的一致界，至多付 $C_\beta e+o(1)$。高次块同样由 (3) 得到这个上界。故
$$
                     \sum_i p_i\mathbb E D_i^*
                       \le (2+o(1))j+C_\beta' e+o(1),                \tag{8}
$$
其中 $C_\beta'$ 不依赖辅助高斯精度常数 $B$。

独立揭示概率和高斯精度分别求导，如[一次谐波插值](sparse.md#插值)的论证，有 $f_u'=\sum_i p_i\mathbb E D_i^*-B j$。由 (3)、(4)、(8)，
$$
          (f_u-l_u)'\le (2-B+C_\beta'+o(1)) e+
                                  C_{\beta,T,B}\Delta(a)+o(1).
$$
取 $B>C_\beta'+3$，先积分再对目标取上确界，由 Gronwall 得 $\Delta(1)=o(1)$。取仅含一次分量的目标即为 (2)。
