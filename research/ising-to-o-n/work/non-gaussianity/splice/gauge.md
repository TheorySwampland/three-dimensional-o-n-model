# 对角消去允许给每一对正负腿各自换单位

**研究推导，待复核。** 在[稀疏消去](cancel.md)中，初图只需非对角行和、列和小，免去[齐次占位](../schur/occupation.md)中的对数损失。在真实余图上检验时，每一对标签都可以按余图自选一个正数，把正腿乘此数、负腿除以此数。这样可利用不同位置响应落在不同量级的情形。

## 占位的对角

令 $Q(p,q)$ 为非负系数的 $m$ 次齐次多仿射实稳定式，$p,q$ 各有 $m$ 个变量，$Q(0,\mathbf1)=1$。写 $H_{ij}$ 为用 $p_i$ 换掉 $q_j$ 的系数。若 $H_{ii}=1$，每行每列的非对角和均至多 $\delta$，$0<\delta<c$，则对任意 $\epsilon_i=\pm1$ 有
$$
          \boxed{\quad |Q(\epsilon,-\epsilon)|
                                \le(C\delta)^{m/2}.\quad}           \tag{1}
$$

在非负点以单项式贡献作概率权。固定 $i$，令 $p_i=0$，$p_j=t$ 于 $j\ne i$，$q=\mathbf1$，$0\le t\le1$。置 $D=-\nabla^2\log Q$，其元非负。在 $t=0$，$D_{p_iq_i}=1$。由[三阶判别式 (4)](../slow/array.md#实稳定多项式的一项微分界)，
$$
 \left|\frac{d}{dt}\sqrt{D_{p_iq_i}}\right|
       \le\left(\sum_{j\ne i}D_{p_ip_j}
                         \sum_{j\ne i}D_{q_ip_j}\right)^{1/2}.
$$
在零元处可先加正数再开方。记 $b=D_{p_iq_i}(1)$。第一份和的积分是 $\partial_{p_i}\log Q$ 的下降量，至多 $1+\delta-b$，因终值至少是 $b$。第二份和的积分是 $q_i$ 选中概率的下降量，至多 $\delta$。确实，在 $p_i=0$ 下将其余 $q_j$ 增至无穷，$q_i$ 的选中概率由 Rayleigh 只会降低，极限时缺位概率至多 $\sum_{j\ne i}H_{ji}$。故
$$
         (1-\sqrt b)^2\le (1+\delta-b)\delta,\qquad
                       b\ge1-C\delta .
$$
最后把 $p_i$ 加到一，则占位概率 $a_i$ 的比值 $a_i/(1-a_i)$ 正是增加以前的 $\partial_{p_i}\log Q$，介于 $b$ 和 $1+\delta$ 之间。

在全一处设 $b_i$ 为 $q_i$ 的占位概率，$c_i$ 为两者同时占位的概率。给定 $q_i$ 占位，其余 $p_j$ 都退回零点只会增大 $p_i$ 的占位概率，故 $c_i\le \sum_{j\ne i} H_{ij}\le\delta$。由齐次性 $\sum(a_i+b_i)=m$，故 $\sum(a_i b_i-c_i)\ge m/4-Cm\delta$。用[占位的对数 Hessian](../schur/occupation.md#齐次占位)于方向 $v=(\epsilon,-\epsilon)$，得
$$
     -\partial_v^2\log Q\le m-4\sum_i(a_i b_i-c_i)\le C m\delta .
$$
$Q(\mathbf1,\mathbf1)\le e^{(1+\delta)m}$，沿 $v$ 的实根展开和算术几何平均即给 (1)。

若只要求上述条件于 $M$ 个指定的对角及其全行全列，其余各行合计仍使 $\sum H_{ij}\le C_*m$，则 (1) 右侧可改为 $[C(C_*)(\delta+1-M/m)]^{m/2}$，$v$ 在其余变量各自的模至多一即可。只须在合计占位时舍去其它对角。

## 在另一张表上保留常数项

仍取这样的 $Q$，现在不作对角归一，若逐项开根号的矩阵 $M_{ij}=\sqrt{H_{ij}}$ 的各行、各列和均至多 $\eta$，其中 $\eta$ 为充分小绝对常数，则
$$
    \boxed{\quad (\textstyle\prod_i\epsilon_i)Q(-\epsilon,\epsilon)
                                      \ge 2^{-m} .\quad}            \tag{2}
$$

令 $e=(0,\mathbf1)$，用实特征值指 $Q(v-t e)$ 的 $m$ 个实根，按升序排列。$e$ 为双曲方向，因为可从严格正向量取极限。在 $e$ 处 $D_{p_i p_j}\le [(M M^\mathsf T)_{ij}]^2$。在对角是等号，非对角由[四标签消去](cancel.md#有限图上的消去)的同一二次齐次证明给出，允许 $H_{ii}\ne1$。于是逐项开根后的 $pp$ 块行和至多 $\eta^2$。由[沿负射线的比较 (5)](../slow/array.md#实稳定多项式的一项微分界)，$Q(e-(t\mathbf1,0))>0$ 于 $0\le t\le 2$。因此
$$
               \tfrac12 e\pm(\epsilon,0)
$$
都属于含 $e$ 的非零分支。这里先用齐次性到达 $\tfrac12 e-(\mathbf1,0)$，再沿正坐标方向增加。由下述单调性，各坐标增加时起初全正的特征值保持全正。

所用单调性如下。若 $b$ 在该分支，则 $v+b$ 的每个有序特征值不小于 $v$ 的对应值。事实上 $Q(v+t e+s b)$ 为二元实稳定式。沿 $e$ 读，$b$ 的根全正，由分支内连续性即知。故 $u e+w b$ 在 $u,w>0$ 时也在同一分支，按[双曲方向的移动](../../continuity/cone-heat.md#三个实根事实)即得稳定性。根的单调性可在严格双曲扰动下由 $s$ 的微小正虚部看出，各个简单 $t$ 根随 $s$ 不增。让 $v$ 略作扰动使所用直线错开 $\mathbb R e$，再取极限即可，次数一时直接成立。对非负坐标方向由取闭包得到同一结论。

由于 $(0,\epsilon)$ 的特征值为各 $\epsilon_i$，对两种符号使用单调性，$(-\epsilon,\epsilon)$ 的有序特征值逐个只移动至多 $1/2$。取乘积即得 (2)。

## 留侧余图的自选单位

取[留侧真实桥](cancel.md#留侧真实桥上的短匹配)的模型、极限次序、固定桥数与未归一测度 $\Pi$。在未动开侧预定 $k$ 对点 $(x_i,y_i)$，写 $g_i=G_\pi(x_i,y_i)>0$，$G=\langle z\,\bar z\rangle$。以 $\theta$ 记分面反射，给每对加镜像对 $(\theta y_i,\theta x_i)$，对应的 $g_i$ 不变。对这 $2k$ 对要求
$$
          H^\pi_{ij}=G_\pi(x_i,y_j)/\sqrt{g_i g_j}
          \quad\text{各行、各列的非对角和均至多 }\delta.
$$
则给任意 $B>0$，$\delta=\delta(B)>0$ 取得充分小后，对某个绝对 $\eta_0>0$ 有
$$
 \boxed{\quad
       \Pi\left\{\text{留侧},\
          \inf_{a_i>0}\sum_{i,j\le k}
             \left(\frac{a_i G_\lambda(x_i,y_j)}
                         {a_j\sqrt{g_i g_j}}\right)^{1/2}
                  <\eta_0 k\right\}
                   \ \lesssim e^{-Bk}.
       \quad}                                                      \tag{3}
$$
各 $a_i$ 无上、下界要求，可随当前余图 $\lambda$ 变化。

从事件中的表删去开根后行或列和超过 $\eta$ 的指标，$\eta_0\le\eta/4$ 使至少一半留下，记为 $I$。在正侧取
$$
                    U_I=\prod_{i\in I}
                             (1-z_{x_i}\bar z_{y_i}/g_i).
$$
在 $\lambda$ 的[齐次多项式](cancel.md#有限图上的消去)中取正腿 $a_i z_{x_i}/\sqrt{g_i}$ 和负腿 $\bar z_{y_i}/(a_i\sqrt{g_i})$。对 (2) 中各号独立作等权平均便正好得到 $\lambda(U_I)\ge 2^{-|I|}$，因为留下的每对所乘两份单位相消。齐次稳定性及系数非负对不齐实际半径仍成立。

另一方面，在 $\pi(U_I\,\theta\bar U_I)$ 中两侧分别独立取号，将负腿与正腿交换至上述指定方向，(1) 直接给出上界 $(C\delta)^{|I|}$。由[留侧的反射平方 (4)](cancel.md#留侧真实桥上的短匹配)，
$$
         \int_{\rm 留侧}|\lambda(U_I)|\,d\Pi
                              \lesssim (C\delta)^{|I|/2}.
$$
对至多 $2^k$ 个 $I$ 求并即可。这一步没有对 $a_i$ 作网格化。与原来相同，末入步删去以后只多常数，预定的多项式多个候选和筛选分母可用 $k\gtrsim\log R$ 支付。
