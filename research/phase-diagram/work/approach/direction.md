# 在最强平面内分离真实两键，直接读取偏置

研究推导，待复核。取[单端偏置](bias.md)的有限周期，$q>0$，允许保留被动正场 $h Z$。平面内原来两轴同强 $\gamma$，改成
$$
             J_X=\gamma+d,\qquad J_Y=\gamma-d
$$
且被动键不动。记改动后期望为 $E_d$，$S_X(d)=E_d X_0X_\Sigma$，$B(d)=E_d Z_e/h$，$e=e_1$。定义实际三点量
$$
       R(d)=\frac{E_d[X_0 X_\Sigma Z_e]}
                        {S_X(d) E_d Z_e}.
$$
零场按 $h\downarrow0$ 在有限周期取值，即将分子、分母中 $Z_e$ 都换成 $Z_e Z_\Sigma$。对 $0\le d<q$ 有
$$
 \boxed{\qquad
       0\le R(d)\le1,\qquad
       6(q+d)R(d)=\frac1{B(d)}-\frac1{S_X(d)} .
              \qquad}                                              \tag{1}
$$
有限图各读数在零附近解析，等式在 $|d|<q$ 同样成立。

在未分离处，用[单端偏置](bias.md)的 $\ell,\bar\ell$，有
$$
 \boxed{\begin{aligned}
     S_X'(0)&=S_X(0)\ell/\gamma,\qquad B'(0)=0,\\
     q(\log R)'(0)&=\ell/\bar\ell-1-(q/\gamma)\ell .
 \end{aligned}}                                                     \tag{2}
$$
第一式也给 $\partial_d\log S_X(0)$ 对实际路径长度的精确测量。若[相界过窄](width.md#若相界比平均步数倒数还窄)，三分量要求该处 (4)，则在[单端偏置 (3)](bias.md#当前参数上的必要条件)的中间参数上，
$$
                  q(\log S_X)'(0)\longrightarrow0,\qquad
                  q(\log R)'(0)\ge c>0 .                           \tag{3}
$$
这将两条角路径的比较换成了同一个真实方向 $d$ 上、二点与归一三点的不同比例。

证明 (1) 的等式只需在 $X,Z$ 平面作总转动，$Y$ 轴键不参与，见[方向 Ward 式](../stream/torque.md)。$R(d)$ 非负由实配对。$d\ge0$ 时，给定活动平方表，$X,Y$ 圆周的两个边谐波分别有系数 $\gamma,d$，所以 $X_0X_\Sigma$ 的条件均值递增，$Z_e$ 的条件均值递减。按[主轴圆周比较](split.md#交叉的负号)对两块平方表用 FKG，即给上界。

在 $d=0$，交换 $X,Y$ 得 $B'(0)=0$。将 $S_X'(0)$ 写成 $X_0X_\Sigma$ 与每边 $X_iX_j-Y_iY_j$ 的乘积期望和，活动转动不变性给
$$
          S_X'(0)=\sum_{i\sim j\ \mathrm{有向}} E_0 X_0 X_iY_j Y_\Sigma .
$$
这正是[两次切口 (1)](bias.md#两个一端加权的等式)的 $EL/\gamma$。对 (1) 的等式微分即可得到 (2)，其中
$$
             1-B(0)/S_X(0)=(q/\gamma)\bar\ell .
$$
在[单端偏置 (3)](bias.md)的证明中已有 $\ell-\bar\ell\ge c\ell$ 和 $q\ell\to0$，故 (3) 成立。这里未证明 $R(d)$ 随 $d$ 不增，亦未从条件独立推断给定活动两点后的径向律仍然正关联。
