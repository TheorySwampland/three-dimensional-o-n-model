# 稀疏真自旋条件下整个后验均值和协方差

沿用[真实钉扎](pin.md)的记号与假设。即三维临界 XY 自由态，$N=R^3$，$X=X_R$，$X_s/X\le C_0(s/R)^{3/2}$（$1\le s\le R$），$X/\sqrt N\to\infty$，沿本列所有归一磁场极限高斯。盒内各点以 $p_i\le T/X$ 独立给出真自旋，$\mathcal P$ 包含全部指示及报告。

写 $U=(s_i)_{i\in RQ}/\sqrt X$，$M$ 为用所有带指示的自旋坐标线性预测 $U$ 的结果，$H_0=\mathbb E[(U-M)(U-M)^{\mathsf T}]$。这里的 $H_0$ 取无条件平均，系数也不依赖实际集合。由[真实钉扎的线性等效精度](pin.md)，若原始自旋两实分量的协方差为 $G_{\rm s}$，
$$
       H_0=X^{-1}(I+G_{\rm s}D)^{-1}G_{\rm s},\qquad
         D=\bigoplus_i \frac{2p_i}{1-p_i} I_2 .
$$

## 结论

以下一致于所述概率表和固定有界的 $t\ge0$，$Z$ 为独立标准实高斯。则
$$
 \boxed{\quad
   \mathbb E D_{\rm KL}\!\left(
      \mathcal L(\sqrt t\,U+Z\mid\mathcal P)
       \ \Big\Vert\ \mathcal N(\sqrt t\,M,I+tH_0)\right)=o(1).
       \quad}                                                       \tag{1}
$$
还有
$$
 \boxed{\quad
    \mathbb E\|\mathbb E[U\mid\mathcal P]-M\|^2+
        \mathbb E\|\operatorname{Cov}(U\mid\mathcal P)-H_0\|_{\rm HS}
                                     =o(1).
      \quad}                                                        \tag{2}
$$
第一项对全部格点求和，第二项允许在两个坐标槽上同时求平方和后开方。由 (1)，报告任何固定个数、依赖实际钉扎结果后选取、算子范数一致有界的线性窗 $L$，均有
$$
        \mathbb E\,d_{\rm BL}
        \big(\mathcal L(LU\mid\mathcal P),\,
             \mathcal N(LM,LH_0L^{\mathsf T})\big)=o(1).
                                                                    \tag{3}
$$
$d_{\rm BL}$ 取上确界和 Lipschitz 常数均不超过一的测试。证明 (1) 比逐个方向的[预测定理](pin.md)需要额外的迹估计。尤其不能把该文的 $o(1)$ 直接按格点个数求和。

## 取整个自旋表作目标

取[局部读数](local.md)的增广表 $W=(W_i)_i$，其中 $W_i=S_i^\circ$，$L=\lceil R\rceil$。记 $G_*=\operatorname{Cov}(W)$。在[钉扎插值](pin.md#增广与插值)中用概率 $ap_i$ 揭示真自旋，高斯报告精度改取
$$
            \frac bX I,\qquad b=b_0+B(1-a)
$$
作用到**所有** $W$ 坐标，$b_0\ge0$ 取值在固定有界区间，$B$ 为充分大的固定数。这样可从误差项中支付整个条件协方差的平方和。令
$$
  P=\bigoplus_i p_i I,\quad P_1=\text{只保留首次块的 }P,\quad
  D_a=(b/X) I+2aP_1(I-aP_1)^{-1},\quad H=(I+G_*D_a)^{-1}G_* .
$$
记 $C=\operatorname{Cov}(W\mid\text{全部资料})$，取向量目标 $J=W/\sqrt X$，$f,l$ 为条件预测和线性预测的期望平方范数，$\Delta=f-l$。则 $R_0=H-\mathbb E C$ 半正定、$\operatorname{tr} R_0=X\Delta$。起点 $\Delta(0)=o(1)$，由[局部报告的熵](local.md)接[整表后验均值 (2)](prediction.md)。

定义
$$
 j=\mathbb E\|C/X\|_{\rm HS}^2,\qquad
 e=\mathbb E\|(C-H)/X\|_{\rm HS}^2,\qquad
 j_P=X^{-1}\mathbb E\|P^{1/2} C\|_{\rm HS}^2 .
$$
用 $H-\mathbb E C=R_0$ 展开，得
$$
 \begin{aligned}
      |j-\|H/X\|_{\rm HS}^2-e|&\le C_Q\Delta,\\
      |j_P-X^{-1}\|P^{1/2}H\|_{\rm HS}^2|
                   &\le T e+C_{Q,T}\Delta .
 \end{aligned}                                                       \tag{4}
$$
这里 $\|H\|\le C_Q X$。直接求导有
$$
        l'\ge 2 X^{-1}\|P_1^{1/2}H\|_{\rm HS}^2
                         -B\|H/X\|_{\rm HS}^2 .
$$
特别地，$X^{-1}\|(P-P_1)^{1/2}H\|_{\rm HS}^2=o(1)$，因为高次块有[平方和上界](local.md#单点恒等式与展开)。

下文的 $H_i$ 表示第 $i$ 点的整组行。由 (1) 的增长输入（即[钉扎前提 (1)](pin.md)），逐壳 $G(x)\le C (X/N)\max(R^{-1},|x|/R)^{-3/2}$，因此
$$
   \max_i\|(G_*)_i\|_{\rm HS}^2\le C (X^2/N)\log(2R),\quad
   \|G_*/X\|_{\rm HS}^2\le C\log(2R).
$$
高次核用[局部读数的二点估计](local.md)给每点平方和 $O(1)$ 即够。由 $H=G_*(I-D_a H)$，对 $H_i,H$ 保留这两项上界，常数可另依赖 $B,T$。特别有
$$
 j\le C_{Q,B,T}\log(2R)+2e,\qquad
 \mathbb E\|\mathbb E[W\mid\text{全部资料}]\|^2
       =\operatorname{tr}(G_*-H)+X\Delta
       \le C_{Q,B,T} X\log(2R)+X\Delta.                               \tag{5}
$$
最后用 $G_*-H\le G_*D_aG_*$。

## 单点的向量误差

仍用[真实钉扎的单点估计](pin.md#单点-fourier-增益)。在第 $i$ 点只略去揭示，记其余资料为 $\mathcal E_i$，$C^{(i)}=\operatorname{Cov}(W\mid\mathcal E_i)$，行块 $v_i^0=C_i^{(i)}/\sqrt X,\ v_i=C_i/\sqrt X,\ w_i=H_i/\sqrt X$。$D_i^*$ 为一次加入这枚揭示时的向量条件增益。记 $L^2$ 角密度误差为 $\varepsilon_i=\|p(\theta)-1\|_{L^2(d\theta/2\pi)}$。高斯倾斜的对数界 $\xi_i$ 用该文的定义，精度改为 $b/X$，仍有
$$
      \Pr(\xi_i>1)\le C e^{-c X},\qquad
      \mathbb E\xi_i^4\le C X^{-2}.
$$
例外事件用 $\|J\|_\infty^2\le C N/X$，在下面各个加权增益和中可忽略。

先说明[单点 Fourier 估计 (6)](pin.md)的改动。在 $\xi_i\le1$ 时，分母有一致正下界。将分子中的零均值向量函数分为首谐波 $u_1$ 及其余项 $u_2$。则
$$
    \int\frac{\|u_1+u_2\|^2}{p}
        \le(1+C_\beta\varepsilon_i)\|u_1\|_2^2+C_\beta\|u_2\|_2^2 .
$$
事实上在分母为一时交叉项为零，改成 $1/p$ 后用
$\|u_1\|_\infty\le\sqrt2\|u_1\|_2$ 和 $\|1/p-1\|_2\le C_\beta\varepsilon_i$。故只需 $L^2$ 密度误差。

再说明该文 (7) 的向量版。若直接使用 $\operatorname{tr} C^{(i)}$，在这里会有维数损失。给定其余真自旋及 $\mathcal E_i$ 后，$J$ 的本站角度振荡至多 $C/\sqrt X$，因为仅固定个数的 $W_j$ 会改变。用 Parseval 和 $g_{i,k}$ 的上确界平方和，处理掉这个振荡所付平方误差至多 $C/X$。对其余部分，记
$$
      e_k=\mathbb E[z_i^k-g_{i,k}\mid s_{j\ne i},\mathcal E_i]
              \qquad(k\ge2).
$$
按[局部恒等式 (1)](local.md)和 Parseval 有 $\sum_{k\ge2}|e_k|^2\le C_\beta\xi_i^2$。剩余误差为 $\operatorname{Cov}(J,e_k\mid\mathcal E_i)$，故对 $k$ 求平方和至多
$$
                    C_\beta \xi_i^2\,\|C^{(i)}/X\|_{\rm op}.          \tag{6}
$$
这是因为对一个标量读数作向量协方差后，范数可先向任意一个单位方向投影再取上确界。

$\mathcal E_i$ 的律等于在本站未揭示的事件下其余资料的律。该事件概率为 $1-ap_i\ge1/2$，因此
$$
             \mathbb E\|C^{(i)}/X\|_{\rm op}^2
                \le 2\mathbb E\|C/X\|_{\rm op}^2
                \le C_Q+4e .
$$
按 $p_i$ 乘 (6) 后取期望求和，用 Cauchy–Schwarz 得总费用
$O_{B,T}(N/X^2)(1+\sqrt e)=o(1)(1+e)$。去掉 $k>L$ 的局部读数只需向量目标的多项式粗界和 $g_{i,k}$ 的阶乘尾。于是
$$
 \sum_i p_i\mathbb E D_i^*
     \le 2\sum_i p_i\mathbb E\|v_i^0\|_{\rm HS}^2
        +C_\beta\sum_i p_i\mathbb E
                  [\varepsilon_i\|v_i^0\|_{\rm HS}^2\,;\ \xi_i\le1]
        +C_\beta\sum_i p_i\mathbb E\|(v_i^0)_{\rm high}\|_{\rm HS}^2
        +o(1)(1+e).                                                  \tag{7}
$$
高次标记只作用在行指标上。

## 处理对数和

对密度误差本身，用[单点恒等式](local.md)和 $\sum|e_k|^2$ 的界，得到
$$
   \mathbb E[\varepsilon_i^2\,;\ \xi_i\le1]
      \le C\mathbb E\|\mathbb E[W_i\mid\mathcal E_i]\|^2
                      +C_{B,T}/X+o(N^{-1}).
$$
末项为截断尾。对 $i$ 求和，用条件 Jensen 和 (5)，再用 $w_i$ 的行上界，得
$$
 \begin{aligned}
 &\sum_i p_i\|w_i\|_{\rm HS}^2
                 \mathbb E[\varepsilon_i\,;\ \xi_i\le1]\\
 &\hspace{4mm}\le C_{B,T}\log(2R)
       \left[\frac{X}{N}\big(\log(2R)+\Delta\big)+\frac1X\right]^{1/2}
       =o(1)(1+\Delta).
 \end{aligned}                                                       \tag{8}
$$
这里 $X/N\lesssim1/R$，允许对数损失。仅用固定点尾平凡给出的无速率小量不足以支付这个对数。

最后比较 $v_i^0$ 和 $v_i$。全协方差公式给
$$
     \|\mathbb E[v_i\mid\mathcal E_i]-v_i^0\|_{\rm HS}^2
                               \le C p_i^2 D_i^* .
$$
用到了 $W_i$ 的范数一致有界，向量外积的 Hilbert–Schmidt 范数等于两个向量范数之积。令 $I=\sum_i p_i\mathbb E D_i^*$，由 Jensen 和平方和不等式得
$$
 \begin{aligned}
 \sum_i p_i\mathbb E\|v_i^0\|_{\rm HS}^2
                   &\le (1+1/X)j_P+C_T I/X,\\
 \sum_i p_i\mathbb E\|v_i^0-w_i\|_{\rm HS}^2
                   &\le 2T e+C_T I/X^2 .
 \end{aligned}
$$
故在 (7) 中，用 (8) 及高次块的 $o(1)$ 处理确定行，将右侧的 $I/X$ 项吸收回来，并用 (5) 控制 $j_P/X$，得到
$$
            I\le 2j_P+C_{\beta,T}'e+o(1)(1+e+\Delta).
$$
按[钉扎插值末段](pin.md#误差吸收)求导，$f'=I-Bj$。代入 (4) 和 $l'$ 的下界，取 $B$ 为充分大的固定数，得
$$
              \Delta'+e\le C_{\beta,B,T}\Delta+o(1).
$$
所以 $\Delta(1)=o(1)$，一致于 $b_0$ 在固定有界区间的取值。

## 条件高斯近似

现在先对整个增广表写 $U^\circ=W/\sqrt X$，$M^\circ$ 为只给真实钉扎后的线性预测，$H^\circ$ 为它的无条件残差协方差。另加独立的观测 $Y_s=\sqrt s\,U^\circ+Z$。最佳线性预测为
$$
          M^\circ+\sqrt s\,H^\circ(I+sH^\circ)^{-1}
                                  (Y_s-\sqrt s\,M^\circ).
$$
这也恰是给定真实钉扎后，以高斯 $\mathcal N(M^\circ,H^\circ)$ 为先验时的后验均值。按[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)对两种先验的报告对数似然比作差，给定真实钉扎取期望，再平均，得到
$$
 \begin{aligned}
 &\mathbb E D_{\rm KL}\big(\mathcal L(Y_t\mid\mathcal P)\,\Vert\,
       \mathcal N(\sqrt t\,M^\circ,I+tH^\circ)\big)\\
 &\hspace{12mm}=\tfrac12\int_0^t
       \mathbb E\|\mathbb E[U^\circ\mid\mathcal P,Y_s]
                    -\operatorname{proj}_{\rm lin}(U^\circ\mid\mathcal P,Y_s)\|^2\,ds
       =o(1).
 \end{aligned}
$$
积分就是上面 $a=1,b_0=s$ 的 $\Delta$。确实，两份对数似然的随机微分分别为预测均值乘报告增量减均值模平方的一半乘时间。真实报告下的条件漂移为第一份预测均值，因此相减给平方差的一半。取一次分量即得 (1)。$b_0=0$ 时给 (2) 第一项。由 (1) 取 $t=1$，按[协方差的熵估计](prediction.md#后验估计)得 (2) 第二项，用任意大固定 $t$ 在两边去噪得 (3)。
