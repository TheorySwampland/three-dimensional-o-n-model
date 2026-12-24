# 一对不同端点再加一枚真二荷标记

**研究推导，待复核。** 任意有限零场铁磁 XY 图，单位圆自旋，记号同[三端比较](minor.md)。取不同点 $x,y$，记 $g=G_{xy}, k=K_{xy}$。令
$$
 S=z_x z_y,\qquad U=\operatorname{Re}(z_x\bar z_y),\qquad
 D=1+k-2g^2,\qquad
 L=\frac{(1-k)D}{2(1+k)}.
$$
记 $\Pi_I$ 为到 $\{z_i^2:i\in I\}$ 张成空间的二阶均方正交投影。任意第三点 $j$ 满足
$$
 \boxed{\qquad
   \|\Pi_{\{x,y,j\}} S\|_2^2-\|\Pi_{\{x,y\}} S\|_2^2
         \le \frac23 L .
       \qquad}                                                       \tag{1}
$$
直接计算 $\|\Pi_{\{x,y\}} S\|_2^2=2g^2/(1+k)$，$\operatorname{Var} U=D/2$，故 $L=1-\|\Pi_{\{x,y\}} S\|_2^2-\operatorname{Var} U$。于是
$$
  \operatorname{Var} U+\tfrac13 L
               \le\langle |z_x z_y-Q|^2\rangle
$$
对支撑在上述三点的任意 $Q=\sum h_i z_i^2$ 成立。这给出[树上全矩阵式 (1)](tree.md#结论)在只有一个非对角点对、对角另多一点时的有圈图版本。以下未控制再加多点时的总投影。

## 固定普通二点时的单边上界

先证明
$$
     g^4\le k,\qquad
     a:=g^2\ \ge\ b-\frac{(1+b)(1-b)^3}{4b^2},
             \qquad b:=\sqrt k>0 .                                 \tag{2}
$$
可以先让所有边耦合严格正且图连通，最后用连续性。写 $C(q)$ 为整电荷特征函数。对两份独立圆周图作 $\theta=\alpha+\delta,\theta'=\alpha-\delta$ 代换。两份 Haar 的乘积仍是 Haar 乘积，作用为各边的 $2J\cos\nabla\alpha\cos\nabla\delta$ 之和，故是非负系数的角色余弦之和。在这张图上两角色余弦协方差非负。确实再复制和取半和半差，两个测试的差各为两份正弦乘负二，将边的余弦乘积按幂展开以后，各项是同一个实积分的平方。由此
$$
    C(q+r) C(q-r)
         =\langle\cos(2q\cdot\alpha)\cos(2r\cdot\delta)\rangle
                         \ge C(q)^2 C(r)^2 .                        \tag{3}
$$
取 $q=r=x-y$ 即得第一式。

对给定 $g$，$k$ 至多为有相同 $g$ 的单边图的值。更一般地，[球面两端权 (2)](sphere.md#固定两端的平面角)给出任意有限 $N$ 时，$t=s_x\cdot s_y$ 的密度相对球面坐标基本律对数凹。因为每个逼近因子 $c+t$ 都非负且对数凹，边指数保留对数凹，取极限即可。选唯一 $J\ge0$ 使单边权 $\exp(Jt)$ 的 $t$ 均值也为 $g$，可用均值导数为方差及其端点值。原密度与单边密度之比对数凹，故原密度较大的部分是一个区间。将密度差乘以在这个区间两端取零、首项为一的二次式再积分，结果非正。两律总量和均值相同，故原律二阶矩不大于单边律二阶矩。

回到 $N=2$ 单边图，仍写 $g,k,a,b$。沿 $J$ 求导并用圆周分部积分，
$$
       1-k=2g/J,\qquad
       g'=(1+b^2-2a)/2,\qquad
       b'=(a-b^2)(1-b^2)/(2 b g)>0 .
$$
最后的严格性也可对 $k=2\langle t^2\rangle-1$ 求导。$J>0$ 时 $\mathbb E[t\mid |t|=r]=r\tanh(Jr)$ 严格递增。于是
$$
      \frac{da}{db}=\frac{2ab(1+b^2-2a)}{(a-b^2)(1-b^2)} .
$$
令 $\phi(b)=b-(1+b)(1-b)^3/(4b^2)$。$b$ 接近零时 $a>\phi(b)$。两者相等时，上式右侧减 $\phi'(b)$ 再乘正分母 $(a-b^2)(1-b^2)$，结果为
$$
   \frac{(1-b)^3}{8b^5}
       \left[b^7+4b^6+8b^5-b^4-b^3-4b^2+1\right]>0 .
$$
为核对末一符号，方括号中的多项式在 $[0,1/2]$ 递减且终值为正。在 $[1/2,1]$ 二阶导至少为十，在 $3/5$ 处值大于 $1/20$，一阶导绝对值小于一。因此不可能出现第一次相等。(2) 的第二式由此在单边图上成立。由 $\phi$ 递增和单边上界即知一般图也成立。

## 剩余投影

令
$$
       \alpha=K_{xj},\qquad \beta=K_{yj},\qquad
       s=\alpha+\beta,\qquad p=\alpha\beta,\qquad
       u=A_j(x,y).
$$
由[逐项命中式](compound.md#一条链)有 $0\le u\le g$。以 $q=x+y-2j,\ r=x-y$ 使用 (3) 得 $p\ge g^2 u^2$。由[两点比较 (2)](minor.md#三端比较)有 $\alpha\ge k\beta,\ \beta\ge k\alpha$。由[两次插入的子式 (5)](minor.md#两次插入的三阶子式)，$u\ge gs/(1+k)$。因此
$$
       2\sqrt p\le s\le (1+k)\min(\sqrt{p/k},u/g).
$$
直接减去对前两点的投影，待增添向量的平方范数为 $V$，与 $S$ 的内积为 $r$，其中
$$
          V=1-\frac{s^2-2(1+k)p}{1-k^2},\qquad
          r=u-\frac{g s}{1+k}.
$$
要证 $r^2\le 2 L V/3$。固定 $p,u$，右减左对 $s$ 凹，故只需证明区间两端。

### 上端

若 $s=(1+k)u/g$，则 $r=0,\ V\ge1-u^2/g^2\ge0$。其余情形记 $v=\sqrt{p/k}\le u/g\le1$，于是 $V=1-v^2,\ r=u-gv$。由 $u\le\min(g,bv/g)$ 可得
$$
      \frac{r^2}{V}
        \le\frac{a(b-a)}{b+a}.
$$
确实 $v\le a/b$ 时用 $u\le bv/g$ 给出递增上界，$v\ge a/b$ 时用 $u\le g$ 给出递减上界。$v=1$ 或 $b=a$ 时可直接看 $r=0$。将上界除以 $L$，用 $2a\le b+a$ 和 (2)，得
$$
      \frac{r^2}{L V}
         \le\frac{1+b^2}{1-b^2}
                   \frac{b-a}{(1-b)^2+2(b-a)}
         \le \frac12 .
$$

### 下端

若 $s=2\sqrt p$，则
$$
    \frac{r^2}{V}
        =\frac{(u-2g\sqrt p/(1+k))^2}{1-2p/(1+k)}
        \le\frac{aD^2}{(1+k)(1+k-2a^2)} .
$$
确实固定 $u$，首项对 $\sqrt p$ 不增，因为 $u\sqrt p\le g$ 且 $r\ge0$。代入 $\sqrt p\ge gu$ 后再用 $u\le g$ 即得。若分母为零，取相应端点的连续形式 $r^2\le 2LV/3$ 即可。

为得所需常数，只须
$$
        \frac23(1-b^2)(1+b^2-2a^2)-2a(1+b^2-2a)\ge0 .
$$
这是关于 $a$ 的凸二次式。当 $0\le b\le4/7$，由 $8b^4+17b^2\le7$ 知判别式非正。当 $4/7\le b\le1$，$\phi(b)$ 已在其极小点 $3(1+b^2)/(4(2+b^2))$ 右侧，因为 $b^4+2b^3-2b^2+4b-2\ge0$。故只须代入 $\phi(b)$，所得为
$$
    \frac{(1-b)^2(1+b^2)}{12b^4}
       \left[b^6+6b^5+2b^4-6b^3+3b^2-4b+2\right]\ge0 .
$$
方括号在 $[4/7,1]$ 的二阶导至少为十八，在 $2/3$ 的值为 $118/729$，一阶导为 $88/81$。这证明 (1)。
