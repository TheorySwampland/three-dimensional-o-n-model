# 从末图总平方的条件特征函数读出时间衰减和零占时

**研究推导，待复核。** 用[重抽奇异性](overlap.md)的实桥或参考概率空间。低阶条件时间矩相同并不自动给出高阶。以下给出另一份精确检验，只需在给定总平方后比较**末图**的快速振荡读数。所用的是连续极限中额外抽取的高斯噪声，不改变格点作用。

## 一份共同的虚参数

固定非负光滑紧支 $\psi$，$v=\psi^2$。用[局部占用平方](../../nullcone/bridge.md)的 $\eta,C_\eta$，$\mathcal W$ 为独立于全部原资料的实空间白噪声。定义随机光滑紧支窗
$$
      V_\epsilon(y)=\sqrt{\frac{\epsilon}{\alpha C_\eta}}
                     \int \psi(z)\eta_\epsilon(z-y)\,d\mathcal W(z).
$$
对任意局部有限实测度 $M,P$，固定它们之后的协方差为
$$
      \mathbb E_{\mathcal W} M(V_\epsilon)P(V_\epsilon)
                         =2 B_\epsilon(M,P).
$$
$B_\epsilon$ 为上引文的局部二次量，空间窗为 $v$。$\mathcal C$ 保留总平方及任意至多 $N-2$ 根末图磁轴，写 $Q_*=\sum_i Q_i^*$，故 $\Theta=Q_*+L$。取任何原样本上的有界实或复读数 $|F|\le1$，不看 $\mathcal W$，令
$$
 \begin{aligned}
      A_\epsilon(t)&=\mathbb E\!\left[
               F e^{itQ_*(V_\epsilon)}
                         \mid \mathcal C,\mathcal W\right],\\
      a(t)&=\mathbb E\!\left[F e^{-t^2 L(v)}\mid\mathcal C\right].
 \end{aligned}
$$
那么
$$
  \boxed{\quad
       \mathbb E\left|e^{-it\Theta(V_\epsilon)}A_\epsilon(t)-a(t)\right|^2
          \le C t^2
               \left(\sqrt\epsilon+
                           (1+\log(1/\epsilon))^{-1/4}\right).
       \quad}                                                        \tag{1}
$$
若 $F\ge0$，左边可换成
$\mathbb E\big||A_\epsilon(t)|-a(t)\big|^2$。若给定[额外的有限个实际取点位置](position.md)，不必限制在原有的 $N-1$ 阶内，对每个固定 $t$ 仍有二阶均方收敛。后者不给上述速率。

证明只需先考虑相位已乘回的版本，其指数等于 $-it L(V_\epsilon)$。对噪声积分，得到给定资料后的
$F e^{-t^2 B_\epsilon(L,L)}$
的平均。与 $a(t)$ 的均方差按 Jensen 和
$|e^{-x}-e^{-y}|^2\le |x-y|$、$x,y\ge0$，上界为
$t^2\mathbb E|B_\epsilon(L,L)-L(v)|$，由[实际占用自乘](../../nullcone/bridge.md#参考积分)为 $O(t^2\sqrt\epsilon)$。

剩下的是给定 $\mathcal C$ 时只关于噪声的方差。按相同条件独立读两份原样本，记占用为 $L,L'$。高斯积分后被积式为 $F\overline{F'}$ 乘
$$
   e^{-t^2 B_\epsilon(L-L',L-L')}
             -e^{-t^2(B_\epsilon(L,L)+B_\epsilon(L',L'))}.
$$
该差在零与 $\min(1,2t^2 B_\epsilon(L,L'))$ 之间。交叉项的期望正好是 $\mathbb E B_\epsilon(\Lambda,\Lambda)$，$\Lambda$ 是条件占用均值。故由[后验小球 (1)](overlap.md#结论)得 (1)。

若多给定了有限个位置，自乘的一次均值收敛仍由取点的时间高矩和原有自乘收敛得到。交叉项的定性消失直接用[互相奇异 (2)](position.md#把上界传回实际条件律)。具体地，两份占用在样本与位置的乘积空间上仍互相奇异，可用
$dL/d(L+L')$ 选取分离集合。用有限个样本指示乘光滑位置窗的和，以 $[0,1]$ 内读数 $b$ 在 $\mathbb E(L+L')$ 下逼近该集合。可先在样本上作有限分割，每片各用一份光滑窗。拆开 $L=bL+(1-b)L$ 和 $L'=bL'+(1-b)L'$，用局部二次型的 Cauchy 及[带权自乘](../../nullcone/bridge.md#允许随路径分配占用)去掉质量小的 $(1-b)L,bL'$。对剩下的一对，在平滑积分中将 $b$ 和 $1-b$ 移到平滑中心，只付趋零的误差，再用同一 Cauchy；所得上界可用 $b(1-b)$ 在 $\mathbb E(L+L')$ 下的积分控制，令逼近误差趋零即可。

## 不使用路径读数的两个比较

取 $F=1$。记 $\Pi$ 为既定的实际单桥概率律，参考概率律为 $\Pi^\circ$；两边 $\mathcal C$ 有同一边缘。令 $A_\epsilon^\circ$ 为参考读数。由 (1)，
$$
     \lim_{\epsilon\downarrow0}
           \mathbb E\big|A_\epsilon(t)-A_\epsilon^\circ(t)\big|^2
       =\mathbb E\left|
             \mathbb E_\Pi[e^{-t^2 L(v)}\mid\mathcal C]
               -\mathbb E_{\Pi^\circ}[e^{-t^2 B(v)}\mid\mathcal C]
                                          \right|^2.                 \tag{2}
$$
因此左侧趋零就是条件时间公式的一项充分必要检验。左侧只用两份给定资料以后的末图磁场律，右侧仍含真实占用。若两边均不再给定切口，可以把 $t$ 改成任意
$$
                 t_\epsilon\longrightarrow\infty,\qquad
         t_\epsilon=o\!\big((\log(1/\epsilon))^{1/8}\big).
$$
此时 (2) 右侧的两个条件指数换成相应的零占时条件概率。尤其
$$
   \boxed{\quad
       \lim_{\epsilon\downarrow0}\mathbb E|A_\epsilon(t_\epsilon)|
                                 =\Pr_\Pi\{L(v)=0\}.
       \quad}                                                        \tag{3}
$$
在给定有限个取点后，(2) 只在这些资料的两份边缘也已知一致时使用；(3) 可先固定 $t$ 送 $\epsilon\downarrow0$ 再送 $t\to\infty$。

取闭直角盒 $D$，$\psi$ 在其内严格为正，盒外为零。以 $c_D$ 表参考桥不进盒的概率。按[预测上界和软命中](../../polar/range.md#固定纵场下的预测)，实际硬命中的上极限至多 $1-c_D$，下极限至少 $1-\Pr_\Pi\{L(v)=0\}$。因此只要真实末图的 (3) 左边不超过 $c_D$，就同时得到硬命中饱和及真实碰盒却不花正定标时间的质量消失。此处的充分条件仍待证明；已知至多 $N-1$ 根整轴的边缘律，尚未确定全部末图平方的这一份条件特征函数。
