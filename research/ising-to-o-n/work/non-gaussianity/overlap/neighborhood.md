# 双臂很小时的终点分布和任意局部删减

**研究推导，待复核。** 用[双臂损失](../spur/barrier.md)的记号。先在一张有限零场铁磁球面图上工作，$N\ge2$。取实际自旋 $\mathbf X_x=\sqrt{2q_x}s_x$，相互作用 $\sum_{x<y}(J_{xy}/2)\mathbf X_x\cdot\mathbf X_y$，$V$ 是任一实轴的二点。用 $R(u,g;v,h)$ 表两条指定桥在同一扣量表上的质量。给 $f\ge0$，置
$$
 W_u=V(u,f),\qquad B(u,v)=R(u,f;v,f),\qquad
 J(u,v)=\frac{B(u,v)}{W_u W_v}.
$$
$J(u,v)$ 是比值，区别于下标写法的边强。对非负起窗 $u$ 且 $W_u>0$，以
$$
        p_u(y)=\frac{V(u,y)f_y}{W_u}
$$
记真实桥的格点终点分布。在剩余图上所有公式照用。

## 两份终点的亲和度

对任意两枚非负起窗 $u,v$，有
$$
 \boxed{\qquad
  \|p_u-p_v\|_{\rm TV}^2
    \le 1-\bigg(\sum_y\sqrt{p_u(y)p_v(y)}\bigg)^2
    \le J(u,v)\le 1 .
        \qquad}                                                     \tag{1}
$$
这里总变差取一半一次范数。第一步为 Cauchy。其次令
$$
 D_{uv}(g,h)=
   \tfrac12[V(u,g)V(v,h)+V(u,h)V(v,g)-R(u,g;v,h)-R(u,h;v,g)] .
$$
按[空轴二次型 (2)](../schur/gram.md#何处确实半正定)，这是关于 $g,h$ 的半正定型。取 $g_y=f_y\delta_y$，因桥质量非负，
$$
    \sqrt{W_u W_v-B(u,v)}
       \le \sum_y\sqrt{D_{uv}(g_y,g_y)}
       \le\sum_y\sqrt{V(u,g_y)V(v,g_y)} .
$$
除回去即可。这一项用的是**定两根不同的起腿、在终点作有号检验**。相应地，若 $|b|\le f$，$V(u,b)=0$，则
$$
              |V(v,b)|\le 2\sqrt{ B(u,v)W_v/W_u}.                 \tag{2}
$$
对无响应的 $v$ 左端也为零。

## 先在未改动的图上计费

再假定 $q_x\le1$，每点入射强度和至多 $K$。给一批点 $S$，记 $A$ 为这些点和全部邻居的并集。允许将触及 $S$ 的边强任意减小，将 $S$ 上的平方半径任意减小，包括完全删除。以波浪号标改动后的量。给定非负根 $u$，$W_u>0$，置
$$
   m=\max_{x\in A} W_x,\quad
   e=\max_{x,y\in A}\sqrt{B(x,y)},\qquad
   e_u=\max_{x\in A}\sqrt{B(u,x)W_x/W_u}.
$$
则只用未改动图有
$$
 \boxed{\quad
   \max_{x\in A}
       \sum_y\big|\widetilde V(x,y)f_y-\widetilde W_x p_u(y)\big|
          \le C^{|S|+1}(e+e_u).
       \quad}                                                       \tag{3}
$$
常数只依赖于 $N,K$。允许改动后完全隔断。若要比较归一分布，除回存留的响应即可。同一计费还有
$$
 \boxed{\quad
     \sum_{y,z} f_y f_z|\widetilde V(y,z)-V(y,z)|
                       \le C^{|S|+1}\Big(m\sqrt{V(f,f)}+\max_{x\in S}f_x W_x\Big) .
         \quad}                                                     \tag{4}
$$
两式均可先看图再选择改动及每个符号。

### 边强插值

把半径改动吸收进边强和外端系数。具体地，以 $\lambda_x\in[0,1]$ 为半径比，$S$ 外取一，固定原自旋半径，将边强作直线插值至 $\lambda_x\lambda_y\widetilde J_{xy}$，将终窗 $f,b$ 同时乘从一到 $\lambda_x$ 的直线插值。最后给输出点 $x$ 乘 $\lambda_x$。插值参数 $s\in[0,1]$，中间图的 $V_s,R_s$ 仍用原半径，窗记 $f_s,b_s$。由配对展开逐项非负，改动后的任一指定配对分子不会增大。配分分母的损失至多 $E=\exp(K|S|)$，因为作用的逐样本变化有此对数上界。所以
$$
       W_{s,x}\le E W_x,\quad B_s(x,y)\le E B(x,y),\quad
                          V_s(f_s,f_s)\le E V(f,f).                \tag{5}
$$
另外 $V_s(x,y)\le2\sqrt{q_x q_y}/N$，且 $V_s(x,y)\le C q_x$。后一式对 $y=x$ 直接成立，对 $y\ne x$ 给定 $x$ 以外的自旋，条件平均的长度至多 $2 q_x K/\sqrt2$，由局部场插值和协方差界即得。又
$$
            q_x f_x\le C_N\sqrt{B(x,x)},\qquad q_x f_x\le C_N W_x
                                                               \tag{6}
$$
由在同一点取四腿及两腿得到。

以下求导公式对任一当前图成立，暂省 $s$。对 $k\ne l$，在列向量固定时按[三种配法](../schur/gram.md#零场下的有号半径导数)有
$$
 \begin{aligned}
   2\partial_{J_{kl}} V(j,b)
     ={}&V(j,k)V(l,b)+V(j,l)V(k,b)\\
        &-N D_{jk}(b,l)-N D_{jl}(b,k)+(N-2)D_{kl}(b,j).
 \end{aligned}                                                      \tag{7}
$$
确实协方差展开为 $-N[V(j,b)V(k,l)-R(j,b;k,l)]+R(j,k;b,l)+R(j,l;b,k)$，代入该文 (1) 即得。单点下标在外腿位置代表单点列。

### 终点列的误差

给 $|b|\le f$，$V(u,b)=0$，令 $H(s)=\max_{x\in A}|V_s(x,b_s)|$。由 (2) 有 $H(0)\le 2e_u$。对 $j,k,l\in A$ 有
$$
  0\le D_{s,jk}(b_s,b_s)\le H(s)^2+E e^2,\qquad
  0\le D_{s,jk}(l,l)\le V_s(j,l)V_s(k,l)\le C .
$$
第一行不取 $V_s(j,b_s),V_s(k,b_s)$ 的绝对窗，只有指定配对项把 $|b_s|$ 放大至 $f_s$。由 Cauchy，(7) 的全部边导数至多 $C(H(s)+\sqrt E e)$。$b_s$ 显式变化给 $\sum_{x\in S}V_s(j,x)f_x\le C|S| e$，这里用了 (6)。边强变化速率总和至多 $K|S|$，故积分并用 Gronwall 给
$$
                   H(1)\le C^{|S|+1}(e+e_u).
$$
对任意 $|\varphi|\le1$，取 $b_y=f_y(\varphi_y-p_u(\varphi))/2$ 即得 (3)。

### 二点表的误差

为证 (4)，先看边导数，仍省 $s$，把 $f$ 理解为当前 $f_s$。在 (7) 对每行 $j_y=f_y\delta_y$ 各选任意 $|b_y|\le f$ 作第二根腿。前两个乘积及 $D_{kl}(b_y,j_y)$ 的绝对和至多 $C W_k W_l$，因为 $B(k,l)\le W_k W_l$。余项由
$$
 \begin{aligned}
 D_{j_y k}(b_y,b_y)&\le W_{j_y}W_k+B(j_y,k)\le 2W_{j_y} W_k,\\
 \sum_y |D_{j_y k}(b_y,l)|
        &\le\sum_y \sqrt{2W_{j_y} W_k V(j_y,l)V(k,l)}
            \le \sqrt{2V(f,f) W_k W_l V(k,l)}
 \end{aligned}
$$
及交换 $k,l$ 的式子控制。由 (5) 和 $m\le C\sqrt{V(f,f)}$，边导数的绝对和至多 $C E^2 m\sqrt{V(f,f)}$，右端恢复原图记号。两份终窗的显式变化至多 $2 E\sum_{x\in S} f_x W_x$，积分得 (4)。

## 活动点及其邻域

假设图度数有界，取单点根 $u$，$A\cup\{u\}$ 中每个点可从 $u$ 沿至多 $L$ 步到达，沿途边强和点平方半径均至少 $\kappa>0$。走过的点可以在 $A$ 外。此时原图有
$$
       \max_{x\in A} W_x\le C_\kappa^L W_u,\qquad
       \max_{x,y\in A\cup\{u\}} B(x,y)
                    \le C_\kappa^{2L}B(u,u) .                       \tag{8}
$$
这由[指定配对移腿](../returnpath/offset.md#按指定配对移动一步)逐步得到。原证明的[有源重数 (2)](../reconnect/edgecount.md#结论)允许不同确定半径。移动一步只须新点的平方半径与该边强有正底，新增的两枚半腿恰在新点计费。因此还可允许 $u$ 的平方半径很小，此时 (8) 的第一式右侧须再除以 $q_u$，第二式除以 $q_u^2$。为统一，以下使用原来包括 $u$ 的下界。

回到[双臂损失 (3)](../spur/barrier.md#任意弱起端桥上的结论)的桥，初图 $V_0(f,f)=1$，$1-\langle X_f^4\rangle_0/3\to0$，起窗任意弱，停在任一未完成的前缀，$u$ 为当前活动点。在当前首根 $a_\tau\ge\eta>0$ 处，由 (3)、(4)、(6)、(8)，有
$$
 \begin{aligned}
  \max_{x\in A}
   \frac{\|\widetilde V(x,\cdot)f_\cdot-\widetilde W_x p_u\|_1}{W_u}
                &\le C_\kappa^{|S|+L+1}\sqrt{J(u,u)},\\
   \sum_{y,z} f_y f_z|\widetilde V(y,z)-V(y,z)|
                &\le C_\kappa^{|S|+L+1} W_u\sqrt{V(f,f)} .
 \end{aligned}                                                       \tag{9}
$$
后一式用 $q_x\ge\kappa$ 得 $f_x\le C_\kappa\sqrt{V(f,f)}$。右端对固定 $|S|,L,\eta,\kappa$ 依概率一致趋零，允许先看到这份余图以后再选择改动和全部测试。若 $u$ 是真首达点，则 $q_u=1$，在未动域内可直接用 $\kappa=\min(1,\beta_*)$。

也可定量选邻域。令 $\delta_\tau=\mathbb E_0[d_{q_*}(f)\mid\mathcal H_\tau]$，$d_q(f)=V_q(f,f)^2-\langle X_f^4\rangle_q/3$。按[单根交错](../spur/single.md#证明)，当前 $d_q(f)$ 在 $[a_\tau^2,a_\tau^2+\delta_\tau]$，而 $V_q(f,f)-B(u,f)/W_u\ge a_\tau-\sqrt{\delta_\tau}$。所以由[双臂损失 (1)–(2)](../spur/barrier.md#有限图的不等式)
$$
              \sqrt{J(u,u)}+\frac{W_u}{\sqrt{V(f,f)}}
                       \le C_{N,\eta}\delta_\tau^{1/4}.
$$
当前 $V(f,f)$ 一致紧，故 (9) 也适用于 $|S|+L\le c_{\kappa,N}\log(1/\delta_\tau)$，其中常数取得充分小，还依赖于度数和强度上界。此处 $\delta_\tau$ 用来说明哪些前缀有保证，不要求能在停止时直接算出它。若改动后的响应至少是 $W_u$ 的固定比例，(9) 的第一式即为归一终点分布的总变差控制。没有从这里推出每次改动都留有此比例，或排除远处大量扣减造成首根上冲。
