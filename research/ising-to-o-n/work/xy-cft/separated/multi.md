# 同一删圈末图的任意多腿与两组连接

**研究推导，待复核。** 沿用[二点稳定性](stability.md)的有限图，$D,n,X,V,g,k(t),b_t$ 同该页。对两份长度同为 $m$ 的有编号列表 $I,J$，允许重复顶点，记
$$
 C_{I;J}=\left(\prod_{u\in I\sqcup J}p_u\right)
         R_{\sum I-\sum J}.
$$
这里 $R$ 取[删圈过程](erasure.md)任一现态，空表读数为一，所以单对 $C_{i;j}=K_{ij}$。读数不要求 $C_{I;J}=C_{J;I}$。将列表中每一个位置独立按相应测试 $f$ 求和并各乘 $(nX)^{-1/2}$，以 $C_m(\mathbf f;\mathbf h)$ 表结果。定义
$$
          b_t(f,h)=n^{-1}f^\mathsf T b_t h .
$$

取一列这样的图，$B,T$ 一致有界，二点稳定性所用 $\epsilon\to0$。另设
$$
       \Delta_r=r!\,b_0(\mathbf1,\mathbf1)^r
                       - C_r(\mathbf1;\mathbf1)(0)\ \longrightarrow\ 0
                                           \qquad(r\text{ 固定}).
                                                                    \tag{1}
$$
这里简记每一槽都放一为 $\mathbf1$。其实 $\Delta_2\to0$ 已给 (1)，用[实分量高阶累积量](../virial/four.md#不同方向可以各自付费)即可。具体说来，$Z=\sum_{i\in D}z_i/\sqrt{nX}$ 有旋转不变律，$\kappa_4(\Re Z)=-3\Delta_2/8$。任意固定高阶的实坐标累积量因而趋零，按配对展开即得 (1)。

## 结论

对任意固定 $m$，一致于每槽绝对值至多一的确定测试和 $0\le t\le T$，
$$
   \boxed{\qquad
       E\left| C_m(\mathbf f;\mathbf h)(t)
             -\sum_{\pi\in\mathfrak S_m}
                       \prod_{\alpha=1}^m b_t(f_\alpha,h_{\pi(\alpha)})
             \right|^2 \ \longrightarrow\ 0 .
             \qquad}                                                \tag{2}
$$
取期望即得从初图出发、两物理源为 $\sum I-\sum J,0$ 的和方向 $m$ 条开迹按**总时间**衰减后的 Wick 式。还可在初图指定一组正端 $U\subset I$ 恰好接到指定负端 $W\subset J$，此时在极限公式中只保留 $\pi(U)=W$ 的项。$m=2$ 时可以任选连接型。当前结论没有给不同路径配上不同的杀死势。

## 任意两组的缺损

在任一现态取两份源 $P+\sum I-\sum J,-P$，端头仍在 $\alpha$ 层；两份配分权除以 $Z_p(P)^2$，所有标签带其 $p$ 因子。令 $D_{U,W}$ 为上述指定连接事件的质量。对等长 $U,W$ 有
$$
            C_{U;W}\,C_{J\setminus W;I\setminus U}
                             =D_{U,W}+E_{U,W},\qquad E_{U,W}\ge0 .   \tag{3}
$$
事实上将由 $I\setminus U$ 出发的整组开迹反向，保留另一种箭头方向。输出的物理荷为
$$
      P+\sum U-\sum W,\qquad
                 -P+\sum (I\setminus U)-\sum(J\setminus W).
$$
新 $\alpha$ 正端为 $U$ 和 $J\setminus W$，负端为 $W$ 和 $I\setminus U$。保留 $U\to W$ 时可逆，故去掉这个限制后的补事件即 $E_{U,W}$。第二因子两表的次序是这一反向所需。

两项 $D_{U,W},E_{U,W}$ 都是指定连接型之和。由[同一删圈对多条路径的衰减](erasure.md#删圈与改变初始荷)，从初态到时刻 $t$ 的期望等于初始相应事件乘全部开迹的总时间衰减后积分。补事件的期望因此不超过初值。

固定 $U$，$|U|=r$，对一切 $W$ 求和，每份连接恰出现一次。取全一测试，记 $L_m=C_m(\mathbf1;\mathbf1)$，$L_0=1$。于是
$$
    0\le E\left[\binom mr L_r(t)L_{m-r}(t)-L_m(t)\right]
          \le \binom mr L_r(0)L_{m-r}(0)-L_m(0)
          \le\Delta_m .                                             \tag{4}
$$
末步用初值的复 Wick 上界。若各槽用不同有号测试，左侧的缺损绝对值的期望仍由 $\Delta_m$ 控制，因为逐表的各补事件均非负。每一项 $E_{U,W}$ 也可单独如此控制。

## 逐阶极限

任意 $I,J$，由[背景改变](erasure.md#删圈与改变初始荷)及半径递减，
$$
               \|C_{I;J}(t)\|_{L^2}\le C_{I;J}(0).
$$
故 $C_m$ 的二阶范数至多 $L_m(0)\le m! B^m$。先证明 (2) 的一阶范数版本。单对由[二点结论 (1)](stability.md#结论)成立。更高阶固定 $U$ 为第一枚正端，对所有单枚负端 $W$ 相加。(3) 左边测试后的每项是单对读数乘一份 $m-1$ 阶读数。以其二阶范数的一致界为代价，先把单对换成确定的 $b_t$。再按归纳假设，对余下读数取一阶极限。这里余下的正负槽对调，但 $b_t$ 是对称的。结合 (4)，恰得所需的配对和。

再对 $2m$ 枚正端及负端用 (4)，取 $r=m$。记 $c_m=m!\,b_t(\mathbf1,\mathbf1)^m$，则
$$
        E L_m(t)^2
         \le \binom{2m}m^{-1}
                     [E L_{2m}(t)+\Delta_{2m}]
         = c_m^2+o(1).
$$
因 $E L_m(t)=c_m+o(1)$，故 $\|L_m(t)-c_m\|_2=o(1)$。对一般测试，记 (2) 绝对值中的差为 $Z$。有 $|Z|\le L_m(t)+m! B^m$，所以
$$
          E |Z|^2\le \|Z\|_2\|L_m(t)-c_m\|_2+
                               2m! B^m E|Z|=o(1).
$$
这就得到 (2)。最后对固定的 $U,W$ 单独使用 (3) 并取期望，两个因子可由 (2) 及 Cauchy 一起换到确定极限。得到两个独立配对和的乘积，等于只取 $\pi(U)=W$ 的和。

以上证明还给出有限图的一致误差。若[二点结论 (1)](stability.md#结论)右边对单位测试的上界为 $\delta^2$，则 (2) 左边至多为
$$
                     C_{B,m}\left(\delta+\sum_{r\le2m}\Delta_r\right).
$$
确实前面的一阶范数归纳至多付 $C_{B,m}(\delta+\sum_{r\le m}\Delta_r)$，全一测试的二阶误差用两倍阶的一阶界，最后一步将乘积用平方和吸收。

取[无接触的四点 Wick 子列](stability.md#三维无接触的-wick-子列)，(1) 的二阶条件也由同一份平滑窗上盖得到。因此 (2) 及指定两组的结论适用于其中的每个极限核，包括倒数平方核。
