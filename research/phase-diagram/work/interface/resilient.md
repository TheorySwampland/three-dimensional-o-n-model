# 一色损失的逐点变场及同一批可变外场

**研究推导，待复核。** 在[反号导数](turn-source.md)中把整组负号转到正交位置可以只读一阶量。在转到正交之前取值，得到每个方向上的损失仍保留原损失的对数分之一。另用实参数代替角变量，可把每个端点的场强逐点放大或缩小，代价也只多一个对数和场强倍数。以下将两条结论用于临界 XY 壳层，在给定负号的场端看到逐点任意扰动后仍然存在的配分比异常。

## 固定场的图

沿用[离散点的记号](terminal.md#离散点)。把全部第二种离散点固定后，其场并入 $B$。只剩普通圆周点、第一种离散点及铁磁边，离散点没有另外的外场。只对普通圆周点加场，定义
$$
      L(A,D;B)=\log\frac{Z(A+D,B)}{Z(A-D,B)},\qquad
      A,D\ge0,\quad B\text{ 任意实表}.
$$
这时 $L(A,D;B)=L(D,A;B)$。记 $H=2+\|A+D\|_1$。只要 $t\ge1$，有
$$
   \boxed{\quad
      \frac{L(A,D;B)}{C t\log(2+t H)}
       \le L(A,D';B)
       \le C t\log(2+t H) L(A,D;B),
           \qquad D/t\le D'\le tD .
        \quad}                                                      \tag{1}
$$
逐点不等号允许每个位置取不同倍数。若 $0<c\le1$，$|b|\le\sqrt{1-c^2}D$，还有
$$
   \boxed{\quad
       \frac{c L(A,D;B)}{C\log(2+H)}
         \le L(A,cD;B+b)
         \le \frac{C\log(2+H)}c L(A,D;B).
       \quad}                                                       \tag{2}
$$
其中 $C$ 为绝对常数。

### 实轴变场

取 $\alpha\in[0,1]$ 的逐点表使 $D'_i=D_i(\alpha_i t+(1-\alpha_i)/t)$。令
$$
                P(z)=Z\big(A+(\alpha z+(1-\alpha)/z) D,B\big).
$$
与[第二种离散点已固定时的证明](terminal.md#离散点)一样，先给第一种离散点加大惩罚逼近，再取在右半平面无零点、实轴上实值的 Laurent 多项式逼近 $P_m$。对严格内点使用 $\operatorname{Re}z>0$ 及 $\operatorname{Re}(1/z)>0$，外场等零处仍先加小正场。任意固定实点 $s>0$ 上有
$$
     \log\left|\frac{P_m(s)}{P_m(-s)}\right|
                   =\frac12\sum_{l}\log\frac{1+v_l(s)}{1-v_l(s)},
          \qquad
     v_l(s)=\frac{2s(-\operatorname{Re}\lambda_l)}
                         {s^2+|\lambda_l|^2},
$$
其中 $\lambda_l$ 是去掉单项式因子后的全部根。只用 $s=1,t$。因 $t^{-1}v_l(1)\le v_l(t)\le t v_l(1)$，只须控制对数。相对于 $P(-s)$，在半径 $c_0 s/(tH)$ 的复邻域内，指数增量模至多 $C c_0$。故 $c_0$ 足够小时 $P_m$ 在该邻域无零点，逼近指标只需取得充分大。于是
$$
                  1-v_l(s)=\frac{|s+\lambda_l|^2}{s^2+|\lambda_l|^2}
                                  \ge c_1/(tH)^2
$$
这里 $|\lambda_l|>2s$ 时直接用常数下界。对数和因此与 $\sum_l v_l(s)$ 相差至多 $C\log(2+tH)$ 倍。送逼近指标至无穷后得 (1)。

### 圆弧变场

取 $\theta\in[0,\pi/2)$ 使 $\cos\theta=c$。使用[圆周转向](turn-source.md#右半平面内没有零点)中的 $P_m$，并把该处的 $b$ 换成 $b/\sin\theta$。$c=1$ 时不必换。对每一内根 $\lambda_l$ 写
$$
       a_l=\frac{2\operatorname{Im}\lambda_l}{1+|\lambda_l|^2},
             \qquad v_l=\frac{-2\operatorname{Re}\lambda_l}{1+|\lambda_l|^2}.
$$
在 $\theta,\pi-\theta$ 处的对数比等于
$$
               \sum_l\log\frac{1+w_l}{1-w_l},\qquad
                 w_l=\frac{c v_l}{1-a_l\sin\theta}.
$$
有 $c v_l/2\le w_l\le 2v_l/c$。在 $e^{\mathrm i(\pi-\theta)}$ 处仍有半径 $c_0/H$ 的无零点邻域，故 $1-w_l\ge c_1/H^2$。同样用 $\theta=0$ 处的对数公式，便得 (2)。

### 任意有界倍数的改动

例如给定常数 $T\ge1$，同时取
$$
          T^{-1}A\le A'\le T A,\quad T^{-1}D\le D'\le T D,
                         \quad |B'-B|\le T(A+D).
$$
由 (1)、(2) 得到
$$
    \boxed{\quad
        \frac{L(A,D;B)}{C_T\log^6(2+H)}
                 \le L(A',D';B')
                 \le C_T\log^6(2+H)L(A,D;B).
           \quad}                                                   \tag{3}
$$
具体地，按 $A,D$ 的比例分摊 $B'-B$，两者都零的点不需改变。先将 $D$ 放大为 $2T D$，取 $c=1/2$ 移入第二轴中分给 $D$ 的差，再将 $TD$ 改为 $D'$。交换 $A,D$ 处理另一份，至多六次。由同一推导，$C_T$ 可以改成 $C T^6$，同时将对数换成 $\log(2+T^2H)$。

## 选出一个外图

现取三维最近邻 XY，$0<\beta\le\beta_c$。假设有[幂次多环带](surface-power.md#可以同时使用幂次多个环带)中的连通集异常，按其末段的自由参考下确界选尺度及好带。记 $d=d_*(R)\ge a n$，$m=\lfloor R^\kappa\rfloor$。采用[触及两端的开簇标号](inside.md)的 $W,z$ 和 $F,F_0$。进一步把仅触内端的第二色离散点也给定，记号表 $\xi$。$\xi$ 取真实样本的值，不在全正图抽取。固定 $W,z,\xi$ 后，按[场端记号](terminal.md#应用于穿透整带的簇)得 $A,D,B$，第一种离散点仍自由。写 $L,L_0$ 为这份内图及其截断图的第一色反号代价。两张图在端点附近相同，只在距场端至少 $c R/m$ 的深处截断。

有
$$
            \mathbb E_\eta L\ge d-O_a(d/m),
              \qquad
            \mathbb E_\eta L_0\le C_a d/m .                         \tag{4}
$$
第二式用原样本相对于自由带图的相对熵 $O_a(d/m)$。连同外带自由配分，给定 $W,\xi$ 及贯穿第二色号后，贯穿第一色 $x$ 的实际负对数条件概率，在实际样本下平均至多是熵上界 $(\log 2)\mathbb E_\eta k$ 加上述相对熵，故为 $O_a(d/m)$。在自由带图中，把 $x$ 换为全正只会使内、外两侧配分各自增大，因只剩第一色铁磁符号。所以 $L_0$ 逐样本至多是这一负对数条件概率。

第一式从[内侧的式 (4)](inside.md#两侧配分)中未给定 $\xi$ 的 $a_F+\ell_F$ 出发。给定 $W,z$ 时，$\xi$ 只接内侧。实际内侧条件律按 $F(z)$ 归一，故 $\xi$ 的条件概率是 $F(z,\xi)/F(z)$，其中按相同先验约定含 $\xi$ 的权。把 $L$ 在此律下平均，就得到
$$
          a_F+\ell_F-
               D\left(\frac{F(z,\cdot)}{F(z)}
                        \Big\Vert\frac{F(+,y,\cdot)}{F(+,y)}\right).
$$
需注意此处相对熵前为负号。可直接比较 $L-L_0$ 避免估计这个熵，如下。

给定 $W,z,\xi$ 后内区仍由共同核补回。以 $r$ 表示在这些记录上自由带图相对于只截断远外侧那一图的对数密度比。由于只截外侧的参考仍包含 $A_R$，按[自由参考下确界](../centerstep/infimum.md#连通集的同类修补)使用共同恢复及核心熵上界，$\eta(r)\ge d-O_a(d/m)$。对同一记录将 $x$ 改成全正所得的 $r$ 绝对值至多 $C n/m$。这是[单轴符号记录比较](label.md#两套开闭记录)及[曲率幂次](surface-power.md#可以同时使用幂次多个环带)，额外给定的 $\xi$ 不影响第一色非负场条件。两份 $r$ 之差恰为 $L-L_0$，因为外侧配分完全相同。因此得 (4) 的第一式。

## 允许在看过外图后选场

在选出的实际记录上，任意依赖记录地按 (3) 改场，作用在两图的同一端。修改后的两份损失记为 $L',L_0'$。则有
$$
  \boxed{\quad
      \mathbb E_\eta\inf (L'-L_0')
                           \ge c_T d/\log^6(2+R)
                    \qquad (R\text{ 充分大}).
          \quad}                                                    \tag{5}
$$
下确界取全部所列改动。事实上 $H\le C_\beta n R\le C_\beta R^5$，故用 (3) 于 (4) 后，减去的量至多 $C_{a,T}d\log^6(2+R)/m$。这说明只控制原来场值的邻域并不足以描述可能的异常，若它存在，必能选出一份记录，使逐点大范围可变场的最小损失仍有式中量级。例子是在 $|B_i|\le T(A_i+D_i)$ 的全部位置同时删除第二轴场。这不影响纯第二轴场端，还没有证明能消去那些场端。
