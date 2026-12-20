# 高斯标记的首根与删点

## 首根比较为何足够

沿用[积和式归约](minor.md#抵消自由高斯项)。取整数 $N=2\alpha\ge2$，$X_i\in\mathbb R^N$ 的列是独立中心高斯，协方差为逆 $M$ 矩阵 $A$。给定非负实列向量 $u$，记 $U=Au$，$e$ 为第一坐标向量。平方用双线性内积。对每个标记集 $S$ 写
$$
 F_S(x)=\mathbb E\prod_{i\in S}\frac{(X_i+\mathrm i\sqrt{2x}\,U_i e)^2}2
       =e^{x u^\mathsf T A u}\mathbb E\left[
         e^{\mathrm i\sqrt{2x}\,\sum u_i X_i^1}
                           \prod_{i\in S}\frac{|X_i|^2}2\right].
$$
首个正根记为 $r_S$，无根则取无穷。$F_S(0)>0$。以下删点比较是[任意图两键锐绝对值界](../amplification.md)的一个充分条件，
$$
                     r_{S\cup\{j\}}\le r_S.                          \tag{1}
$$
**这里没有对任意标记数证明 (1)。** 下文证明标记总数不超过三时成立，另给出任意标记数的路径判据。

事实上，取 $Y_i=X_i^2$ 表示第二坐标。乘入 $Y_cY_d$ 的未归一特征函数，除去高斯指数后等于
$$
  \sum_{(i_1,\ldots,i_k)}
     A_{c i_1}A_{i_1 i_2}\cdots A_{i_k d}\,
                           F_{S\setminus\{i_1,\ldots,i_k\}}(x).
                                                                         \tag{2}
$$
求和遍历 $S$ 中互异点的有序表，空表项为 $A_{cd}F_S$。从横向腿 $c$ 出发作 Wick 配对即可，每个经过的标记有两种接法，消去分母 $2$，且横向坐标没有平移。若 (1) 对所有图成立，(2) 在首根处非负。

用[克隆与固定半径极限](minor.md#固定半径极限)逼近任一给定球面图。先固定重复数 $L$ 取克隆耦合到无穷，再取 $L$ 到无穷。归一特征函数及乘入 $Y_cY_d$ 的版本均在实紧区间上一致收敛，理由是相同的矩收敛、一致可积及对频率的一致导数界。对[单点附近的试验](../first-root.md#单点附近)，极限首根为单根，前面严格正，后面紧邻处严格负。因此沿适当对角列，逼近式的首根收敛到极限首根。由 (2) 和[首根处的横向读数](../first-root.md#首根处只读横向两点)，得到所需充分性。此论证只用首个正根，不要求其他根与删点式交错。

## 实根性与归一化

$F_S(x)$ 的根全为正实数。确实，对每个标记点引入 Lorentz 变量 $z_i=(z_{i0},z_i')$。以
$\prod_{i\in S}(-z_{i0}^2+|z_i'|^2)/2^{|S|}$ 为初值，施行
$$
 \exp\left[-\frac12\sum_{i,k\in S}A_{ik}
  (\partial_{i0}\partial_{k0}-\nabla_i'\cdot\nabla_k')\right].
$$
$A$ 是非负向量外积和的极限。写 $D=A^{-1}$，用
$A=\int_0^\infty e^{-tD/2}e^{-tD/2}\,dt$，且 $e^{-tD/2}$ 逐项非负即可。故[波算子闭包](../../continuity/cone-heat.md#陈述)给出沿未来锥乘积的双曲性。代入 $z_i=(t U_i,0)$ 即得 $F_S(t^2/2)$，可由高斯微分公式直接核对。$U$ 含零时用 $u+\epsilon\mathbf1$ 逼近，常数项不为零。

只需考虑所有 $U_i>0$。用正对角合同把 $U$ 化为全一，所乘的正标量不影响根。此时 $A^{-1}\mathbf1\ge0$，取主子阵仍保留条件，由[余子式中的条件协方差](minor.md#向量归一与非对角检验)有
$$
                A_{ik}\le A_{ii},\qquad
                A_{ij}A_{ik}\le A_{ii}A_{jk}.                         \tag{3}
$$
先取 $A$ 逐项正，下文无条件结论可对 $A^{-1}$ 加 $\epsilon(n I-\mathbf1\mathbf1^\mathsf T)$ 后取极限。因实根性与非零常数项，首根在扩充正半轴连续。

## 插入标记的公式

设 $U=\mathbf1$。$F_S$ 是 $S$ 上有向圈和有向开路径的不交覆盖之和。每条弧带权 $A_{ik}$，每个圈再乘 $\alpha$，每条开路径再乘 $-x$，两类均允许单点。取 $T=\operatorname{diag}(t_i)$，从
$$
 \det(I-AT)^{-\alpha}
 \exp\left[-x\mathbf1^\mathsf T T(I-AT)^{-1}\mathbf1\right]
$$
取 $\prod_{i\in S} t_i$ 的系数即得此式。这也是高斯二次指数公式。

对 $i,k\in S$，令 $\gamma:i\to k$ 遍历 $S$ 内简单有向路径，$i=k$ 时只含单点。记
$$
 \begin{aligned}
 w_\gamma&=\prod_{e\in\gamma} A_e,&
 L_\gamma&=\sum_{e\in\gamma}1/A_e,\\
 R_{ik}&=\sum_{\gamma:i\to k} w_\gamma F_{S\setminus\gamma},&
 M_i&=\sum_k R_{ik},\\
 C_{ik}&=\sum_{\gamma:i\to k}(\alpha-x L_\gamma)
                                  w_\gamma F_{S\setminus\gamma}.
 \end{aligned}
$$
$C,R$ 对称。设新点 $j\notin S$，记 $a=A_{jj},\ b_i=A_{ij}$。则
$$
   (CA)_{ii}=F_S+xM_i,\qquad
   F_{S\cup\{j\}}=(\alpha a-x)F_S+b^\mathsf T C b-2x b^\mathsf T M .  \tag{4}
$$
第一式在含 $i$ 的圈中剪断进入 $i$ 的弧得到 $\gamma$。含 $i$ 的开路径先补成圈，再剪同一弧。补弧恰为进入 $i$ 的弧时，原开路径从 $i$ 出发，给 $-x M_i$。其余情形补弧在 $\gamma$ 内，给 $-x L_\gamma$。第二式按 $j$ 单独成分、在非平凡圈中、在非平凡开路径内部或在其端点区分。在路径内部时去掉 $j$ 并把两边合并成一弧，即解释 $1/A_e$ 的因子。

## 逐路径判据

现在取 $x=r_S$，设对 $S$ 及其子集的删点比较已成立。则 $R_{ik}\ge0$，所有 $F_{S\setminus\gamma}\ge0$。记
$$
  d_i=b_i^2/A_{ii},\qquad
  \Delta_{ik}=b_i b_k-\tfrac12 A_{ik}(d_i+d_k),\qquad
  E_{ik}=b_i+b_k-\tfrac12(d_i+d_k).
$$
在 (4) 第二式减去各行恒等式 $d_i[(CA)_{ii}-xM_i]=0$，得到
$$
 F_{S\cup\{j\}}(x)=\sum_{i,k}\sum_{\gamma:i\to k}
   w_\gamma F_{S\setminus\gamma}(x)
       \left[(\alpha-xL_\gamma)\Delta_{ik}-x E_{ik}\right].          \tag{5}
$$
由 (3)，$\Delta_{ik}\ge0,\ \Delta_{ii}=0$，且 $d_i\le b_i$。令 $m=\min(A_{ii},A_{kk})$，则
$$
 \begin{aligned}
 (2m-A_{ik})E_{ik}-\Delta_{ik}
   &=(2m-A_{ik})(b_i+b_k)-(m-A_{ik})(d_i+d_k)-b_i b_k\\
   &\ge m(b_i+b_k)-b_i b_k\ge0 .
 \end{aligned}
$$
最后一步用 $\min(b_i,b_k)\le m$。以 $1/A_{ik}$ 为边长，记 $S$ 中的最短距离为 $\ell_S(i,k)$。因此若
$$
 \boxed{\qquad
    r_S\left[\ell_S(i,k)+\frac1{2\min(A_{ii},A_{kk})-A_{ik}}\right]
           \ge\alpha\qquad(i\ne k\in S),
   \qquad}                                                         \tag{6}
$$
则 (5) 每一项非正，故首根比较成立。

## 三个标记

$|S|=1$ 时 (6) 为空。设 $|S|=2$，$a_i=A_{ii},\ m=\min a_i,\ d=A_{12}=tm,\ 0<t\le1$。这时
$$
          F_S(x)=(\alpha a_1-x)(\alpha a_2-x)+\alpha d^2-2xd.
$$
在 $0\le x\le\alpha m$ 上，把两个对角元都换成 $m$ 只会减小此式。换后首根不超过 $\alpha m$，故
$$
 r_S\ge m\left(\alpha+t-\sqrt{\alpha t(2-t)+t^2}\right)
       \ge \alpha m t(2-t)/2 .
$$
末步把根号移项后平方，即需
$\alpha(1-t+t^2/2)^2\ge t^2(1-t)$，由 $\alpha\ge1/2$ 及
$$
              (1-t+t^2/2)^2-2t^2(1-t)=(1-t-t^2/2)^2
$$
得到。这个下界正是 (6)。因此添加第三个标记时 (1) 成立。

## 对角占优的例子

任意标记数下，归一化后设 $m=\min_i A_{ii}$，并假设
$$
     \max_{i\ne k} A_{ik}\le m/2,\qquad
     h=\frac{4}{\alpha m}\max_i\sum_{k\ne i}A_{ik}\le 1-\sqrt{2/3}.
$$
则在 $0\le x\le\alpha m/2$ 上，对每个非空子集有
$F_S/F_{S\setminus i}\ge\alpha m/4$。按大小归纳，分解含 $i$ 的成分。单点至少给 $\alpha m/2$，丢弃其余正圈。经过 $i$ 的 $d$ 弧开路径按 $i$ 在路径的 $d+1$ 个位置分类，用行和及更小集合上的比值界，负项绝对值至多
$$
       x\sum_{d\ge1}(d+1)h^d\le\alpha m/4 .
$$
于是所有首根均大于 $\alpha m/2$，且所有非零距离至少为 $2/m$。对各子集用 (6) 归纳，即有 (1)。

## 一个过强的逐项比较

一般情形下，(6) 中的首根可以被远处的许多标记拉低。若在 $x=r_S$ 有逐项比较
$$
                        (CA)_{ik}\le 2x M_i ,                        \tag{7}
$$
也足以完成归纳。这里 $A$ 取 $S$ 的主子阵。由 Schur 补，$b=Av$ 对某个 $v\ge0,\ \sum v_i\le1$ 成立。于是 $Cb\le2xM$，代入 (4) 即可。(7) 中的常数若改为一则未必成立。取
$A=\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$，
上面的二点式在 $x=\alpha$ 为 $-\alpha$，故首根小于 $\alpha$。此时
$(CA)_{12}-(CA)_{11}=\alpha-x>0$ 而 $(CA)_{11}=x M_1$。

## 十二点链否定逐项比较

实际上 (7) 自身在 $N=5$ 也会失败。取 $\alpha=5/2$，$S=\{0,\ldots,11\}$，
$$
                A_{ik}=4^{\min(i,k)},\qquad U=\mathbf1=A e_0 .
$$
这是从方差一出发、每次加上独立增量的高斯链，其精度矩阵由增量的平方差和给出，满足所有条件。记 $Z_i=X_i+\mathrm i\sqrt{2x}\,e$，$P=\prod_{i\in S}Z_i^2/2^{12}$。高斯分部积分给
$$
              (CA)_{0,11}-x M_0
                        =\tfrac12\mathbb E[Z_{11}\cdot\nabla_0 P].
$$
确实 $C_{ik}=\mathbb E[\nabla_i\cdot\nabla_k P]/2$，由协方差微分或路径展开得到，$\mathbb E[\nabla_i P]=\mathrm i\sqrt{2x}M_i e$ 由开路径端点展开得到。

以下给出有理数检验。以 $r$ 表示归一化的平方半径 $Z_i^2/(2\cdot4^i)$。在一元多项式上定义
$$
 L_{b,h,d}(r^p)=\sum_{k=0}^p\binom pk (b+k)_{p-k}h^{p-k}d^k r^k,
 \qquad (s)_j=s(s+1)\cdots(s+j-1).
$$
这是方差 $h$、均值平方模为 $2dr$ 的高斯向量的半平方模矩，$b$ 为维数的一半，直接展开矩母函数
$(1-h t)^{-b}\exp(dr t/(1-h t))$ 即得。另乘一个向量坐标时，取出该坐标的均值并将 $b$ 换成 $b+1$，由同一矩母函数对均值求导可见。

初始化 $p=q=1$，共迭代十一次
$$
       p\gets L_{\alpha,3/4,1/4}(r p),\qquad
       q\gets L_{\alpha+1,3/4,1/4}(r q).
$$
再计算
$$
  W=L_{\alpha,1,1}(r p),\qquad B=L_{\alpha+1,1,1}(p),\qquad
  H=L_{\alpha,1,1}(r q).
$$
从右端依次作条件积分，最后积分 $Z_0$，可得
$$
 \frac1{\prod_{i=0}^{11}4^i}\left(F_S(x),\,M_0,\,(CA)_{0,11}-x M_0\right)
                                  =(W(-x), B(-x), H(-x)).
$$
$q$ 递推中带的是未归一化的向量坐标，其逐步条件均值就是前一时刻的向量坐标。

置 $l=214324/10^5,\ h=214325/10^5$。把 $W,B,H$ 同除以 $W(0)$ 后，由上式的有限求和有
$$
 \begin{gathered}
  10^{-6}<W(-l)<2\cdot10^{-6},\qquad
  -2\cdot10^{-6}< W(-h)<-10^{-6},\\
  [r^k] W(r-h)>0\quad(1\le k\le12),\\
  0.290<B(-x)<0.291,\qquad 0.767<H(-x)<0.768
                      \qquad(l\le x\le h).
 \end{gathered}
$$
末行按非负系数逐项界，取下界时偶次幂用 $l$、奇次幂用 $h$，取上界时相反。因此 $l<r_S<h$，在首根处
$$
             \frac{(CA)_{0,11}}{x M_0}
                  =1+\frac{H(-x)}{x B(-x)}>2.22 .
$$
这说明不能把 (4) 中的二次型比较逐行拆开。它没有否定 (1)。
